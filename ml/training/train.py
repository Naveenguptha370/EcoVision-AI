"""Reproducible training script for EcoVision AI waste classification models."""

from __future__ import annotations

import argparse
import json
import random
import time
from pathlib import Path

import numpy as np

from ml.categories import CATEGORY_KEYS, NUM_CLASSES
from ml.preprocessing.transforms import build_eval_transforms, build_train_transforms
from ml.training.losses import build_criterion
from ml.training.model import SUPPORTED_ARCHITECTURES, build_classifier


def set_seed(seed: int) -> None:
    import torch

    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def run_epoch(model, loader, criterion, optimizer, device, train: bool = True):
    import torch

    model.train(train)
    running_loss = 0.0
    correct = 0
    total = 0

    context = torch.enable_grad() if train else torch.no_grad()
    with context:
        for inputs, targets in loader:
            inputs, targets = inputs.to(device), targets.to(device)
            if train:
                optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, targets)
            if train:
                loss.backward()
                optimizer.step()

            running_loss += loss.item() * inputs.size(0)
            preds = outputs.argmax(dim=1)
            correct += (preds == targets).sum().item()
            total += targets.size(0)

    avg_loss = running_loss / max(total, 1)
    accuracy = correct / max(total, 1)
    return avg_loss, accuracy


def train(args: argparse.Namespace) -> None:
    import torch
    from torch.utils.data import DataLoader
    from torchvision.datasets import ImageFolder

    set_seed(args.seed)
    device = torch.device("cuda" if torch.cuda.is_available() and not args.cpu else "cpu")

    train_ds = ImageFolder(args.data_dir / "train", transform=build_train_transforms(args.image_size))
    val_ds = ImageFolder(args.data_dir / "val", transform=build_eval_transforms(args.image_size))

    train_loader = DataLoader(train_ds, batch_size=args.batch_size, shuffle=True, num_workers=args.workers)
    val_loader = DataLoader(val_ds, batch_size=args.batch_size, shuffle=False, num_workers=args.workers)

    class_counts = [0] * len(train_ds.classes)
    for _, target in train_ds.samples:
        class_counts[target] += 1

    model = build_classifier(
        architecture=args.architecture,
        num_classes=len(train_ds.classes),
        pretrained=not args.no_pretrained,
    ).to(device)
    criterion = build_criterion(class_counts=class_counts, label_smoothing=args.label_smoothing).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=args.epochs)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    best_val_loss = float("inf")
    patience_counter = 0
    history = []
    start_time = time.time()

    for epoch in range(1, args.epochs + 1):
        tr_loss, tr_acc = run_epoch(model, train_loader, criterion, optimizer, device, train=True)
        va_loss, va_acc = run_epoch(model, val_loader, criterion, optimizer, device, train=False)
        scheduler.step()

        record = {
            "epoch": epoch,
            "train_loss": round(tr_loss, 5),
            "train_acc": round(tr_acc, 5),
            "val_loss": round(va_loss, 5),
            "val_acc": round(va_acc, 5),
        }
        history.append(record)
        print(f"Epoch {epoch:02d}/{args.epochs} | train_loss={tr_loss:.4f} acc={tr_acc:.4f} | val_loss={va_loss:.4f} acc={va_acc:.4f}")

        if va_loss < best_val_loss:
            best_val_loss = va_loss
            patience_counter = 0
            ckpt_path = args.output_dir / f"ecovision_{args.architecture}.pt"
            torch.save(
                {
                    "architecture": args.architecture,
                    "classes": train_ds.classes,
                    "image_size": args.image_size,
                    "state_dict": model.state_dict(),
                    "best_val_loss": best_val_loss,
                    "best_val_acc": va_acc,
                    "seed": args.seed,
                },
                ckpt_path,
            )
        else:
            patience_counter += 1
            if patience_counter >= args.patience:
                print(f"Early stopping triggered at epoch {epoch}.")
                break

    meta = {
        "architecture": args.architecture,
        "classes": train_ds.classes,
        "canonical_classes_expected": NUM_CLASSES,
        "canonical_keys": CATEGORY_KEYS,
        "seed": args.seed,
        "elapsed_seconds": round(time.time() - start_time, 2),
        "history": history,
    }
    (args.output_dir / "training_history.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train EcoVision AI waste classifier")
    parser.add_argument("--data-dir", type=Path, required=True, help="Directory with train/ and val/ folders")
    parser.add_argument("--output-dir", type=Path, default=Path("ml/models"))
    parser.add_argument("--architecture", choices=SUPPORTED_ARCHITECTURES, default="mobilenet_v2")
    parser.add_argument("--epochs", type=int, default=20)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--weight-decay", type=float, default=1e-4)
    parser.add_argument("--label-smoothing", type=float, default=0.05)
    parser.add_argument("--image-size", type=int, default=224)
    parser.add_argument("--patience", type=int, default=5)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--no-pretrained", action="store_true")
    parser.add_argument("--cpu", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    train(parse_args())
