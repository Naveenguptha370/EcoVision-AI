"""Transfer learning model factory for EcoVision AI waste classification."""

from __future__ import annotations

from ml.categories import NUM_CLASSES

SUPPORTED_ARCHITECTURES = ("mobilenet_v2", "efficientnet_b0", "resnet18")


def build_classifier(
    architecture: str = "mobilenet_v2",
    num_classes: int = NUM_CLASSES,
    pretrained: bool = True,
    dropout: float = 0.25,
):
    """Instantiate a torchvision classification backbone adapted for EcoVision AI."""
    import torch.nn as nn
    from torchvision import models

    arch = architecture.lower()
    if arch == "mobilenet_v2":
        weights = models.MobileNet_V2_Weights.DEFAULT if pretrained else None
        model = models.mobilenet_v2(weights=weights)
        in_features = model.classifier[1].in_features
        model.classifier = nn.Sequential(
            nn.Dropout(p=dropout),
            nn.Linear(in_features, num_classes),
        )
        return model

    if arch == "efficientnet_b0":
        weights = models.EfficientNet_B0_Weights.DEFAULT if pretrained else None
        model = models.efficientnet_b0(weights=weights)
        in_features = model.classifier[1].in_features
        model.classifier = nn.Sequential(
            nn.Dropout(p=dropout),
            nn.Linear(in_features, num_classes),
        )
        return model

    if arch == "resnet18":
        weights = models.ResNet18_Weights.DEFAULT if pretrained else None
        model = models.resnet18(weights=weights)
        in_features = model.fc.in_features
        model.fc = nn.Sequential(
            nn.Dropout(p=dropout),
            nn.Linear(in_features, num_classes),
        )
        return model

    raise ValueError(
        f"Unsupported architecture '{architecture}'. Choose from {SUPPORTED_ARCHITECTURES}."
    )
