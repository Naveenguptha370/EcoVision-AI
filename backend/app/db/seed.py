"""Database seeding utilities for recycling rules and optional admin account."""

from __future__ import annotations

from sqlalchemy.orm import Session

from backend.app.core.config import get_settings
from backend.app.core.security import hash_password
from backend.app.db.models import RecyclingRule, User
from ml.categories import WASTE_CATEGORIES

ENVIRONMENTAL_FACTS = {
    "plastic": "Recycling one ton of plastic can save thousands of kilowatt-hours of energy compared to virgin resin production.",
    "paper": "Paper fibers can typically be recycled 5 to 7 times before becoming too short for new paper products.",
    "cardboard": "Flattening corrugated cardboard reduces collection volume and helps prevent moisture damage during transport.",
    "glass": "Container glass can be recycled repeatedly without losing structural purity or quality.",
    "metal": "Recycling aluminum cans requires far less energy than producing new aluminum from raw bauxite ore.",
    "organic_waste": "Diverting food scraps to compost lowers methane emissions that occur when organics decompose in landfills.",
    "electronic_waste": "E-waste contains recoverable metals alongside hazardous substances that require specialized processing.",
    "general_waste": "Minimizing general waste starts with reducing single-use packaging and separating clean recyclables.",
    "other_recyclable": "Drop-off recycling programs expand recovery for specialty materials like textiles, cartons, and batteries.",
    "other_non_recyclable": "Preventing non-recyclables from entering recycling bins reduces costly contamination and rejected loads.",
}


def seed_database(db: Session) -> None:
    existing_count = db.query(RecyclingRule).count()
    if existing_count == 0:
        for cat in WASTE_CATEGORIES:
            db.add(
                RecyclingRule(
                    category_key=cat["key"],
                    region="Global Default",
                    recyclability=cat["recyclability"],
                    bin_color=cat["bin_color"],
                    instructions=cat["disposal_tip"],
                    contamination_warning=cat["contamination_note"],
                    environmental_fact=ENVIRONMENTAL_FACTS.get(cat["key"], "Proper waste sorting reduces environmental impact."),
                )
            )
        db.commit()

    settings = get_settings()
    if settings.INITIAL_ADMIN_EMAIL and settings.INITIAL_ADMIN_PASSWORD:
        existing_admin = db.query(User).filter(User.email == settings.INITIAL_ADMIN_EMAIL.lower()).first()
        if not existing_admin:
            db.add(
                User(
                    email=settings.INITIAL_ADMIN_EMAIL.lower(),
                    full_name=settings.INITIAL_ADMIN_NAME,
                    hashed_password=hash_password(settings.INITIAL_ADMIN_PASSWORD),
                    role="admin",
                    is_active=True,
                )
            )
            db.commit()
