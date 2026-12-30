"""Standalone reproducible CLI inference matching backend preprocessing."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

from ml.categories import CATEGORY_BY_KEY
from ml.preprocessing.transforms import build_eval_transforms
from ml.training.model import build_classifier


def predict_image(image_path: Path, checkpoint_path: Path, top_k: int = 3) -> dict:
    import torch

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    ckpt = torch.load(checkpoint_path, map_location=device, weights_only=True)
    classes = ckpt["classes"]
    transform = build_eval_transforms(ckpt.get("image_size", 224))

    model = build_classifier(ckpt["architecture"], num_classes=len(classes), pretrained=False).to(device)
    model.load_state_dict(ckpt["state_dict"])
    model.eval()

    with Image.open(image_path) as img:
        img = ImageOps.exif_transpose(img).convert("RGB")
        tensor = transform(img).unsqueeze(0).to(device)

    with torch.no_grad():
        probs = torch.softmax(model(tensor), dim=1)[0]
        values, indices = torch.topk(probs, k=min(top_k, len(classes)))

    top_preds = []
    for prob, idx in zip(values.tolist(), indices.tolist()):
        key = classes[idx]
        meta = CATEGORY_BY_KEY.get(key, {})
        top_preds.append(
            {
                "category": key,
                "display_name": meta.get("display_name", key),
                "confidence": round(prob, 4),
                "recyclability": meta.get("recyclability", "conditional"),
            }
        )
    return {"image": str(image_path), "predictions": top_preds}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run waste classification on a single image")
    parser.add_argument("--image", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--top-k", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(predict_image(args.image, args.checkpoint, top_k=args.top_k), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
