"""Export trained EcoVision AI checkpoints to TorchScript or ONNX."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from ml.training.model import build_classifier


def export_model(checkpoint_path: Path, fmt: str = "torchscript", output_path: Path | None = None) -> Path:
    import torch

    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    classes = ckpt["classes"]
    arch = ckpt["architecture"]
    image_size = ckpt.get("image_size", 224)

    model = build_classifier(architecture=arch, num_classes=len(classes), pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    model.eval()

    dummy = torch.randn(1, 3, image_size, image_size)
    if fmt == "torchscript":
        target = output_path or checkpoint_path.with_suffix(".torchscript.pt")
        traced = torch.jit.trace(model, dummy)
        traced.save(str(target))
    elif fmt == "onnx":
        target = output_path or checkpoint_path.with_suffix(".onnx")
        torch.onnx.export(
            model,
            dummy,
            str(target),
            input_names=["image"],
            output_names=["logits"],
            dynamic_axes={"image": {0: "batch"}, "logits": {0: "batch"}},
            opset_version=17,
        )
    else:
        raise ValueError(f"Unsupported export format: {fmt}")

    meta_path = target.with_suffix(".meta.json")
    meta_path.write_text(
        json.dumps(
            {
                "architecture": arch,
                "classes": classes,
                "image_size": image_size,
                "format": fmt,
                "source_checkpoint": str(checkpoint_path),
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description="Export EcoVision AI checkpoint")
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--format", choices=["torchscript", "onnx"], default="torchscript")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    out = export_model(args.checkpoint, fmt=args.format, output_path=args.output)
    print(f"Exported model to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
