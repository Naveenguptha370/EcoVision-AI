"""Canonical 10-class waste category taxonomy for EcoVision AI."""

from typing import Dict, List, TypedDict


class WasteCategoryMeta(TypedDict):
    id: int
    key: str
    display_name: str
    recyclability: str  # "recyclable", "non_recyclable", "conditional"
    bin_color: str
    contamination_note: str
    disposal_tip: str


WASTE_CATEGORIES: List[WasteCategoryMeta] = [
    {
        "id": 0,
        "key": "plastic",
        "display_name": "Plastic",
        "recyclability": "conditional",
        "bin_color": "blue",
        "contamination_note": "Must be rinsed and free of food grease. Check resin code (#1 PET, #2 HDPE are widely accepted; #3-#7 vary locally).",
        "disposal_tip": "Empty, rinse, and dry plastic containers. Remove loose caps only if required by your municipality.",
    },
    {
        "id": 1,
        "key": "paper",
        "display_name": "Paper",
        "recyclability": "recyclable",
        "bin_color": "blue",
        "contamination_note": "Greasy, wet, or wax-coated paper (e.g., soiled napkins) is non-recyclable.",
        "disposal_tip": "Keep clean and dry. Place office paper, newspapers, and magazines in the paper recycling bin.",
    },
    {
        "id": 2,
        "key": "cardboard",
        "display_name": "Cardboard",
        "recyclability": "recyclable",
        "bin_color": "blue",
        "contamination_note": "Food-stained sections (such as oily pizza box bottoms) must be torn off and composted or trashed.",
        "disposal_tip": "Flatten boxes and remove heavy packing tape or plastic inserts before recycling.",
    },
    {
        "id": 3,
        "key": "glass",
        "display_name": "Glass",
        "recyclability": "recyclable",
        "bin_color": "green",
        "contamination_note": "Drinking glasses, mirrors, ceramics, and window panes have different melting points and must not be mixed with bottle glass.",
        "disposal_tip": "Rinse glass bottles and jars. Separate by color if required by your local center.",
    },
    {
        "id": 4,
        "key": "metal",
        "display_name": "Metal",
        "recyclability": "recyclable",
        "bin_color": "yellow",
        "contamination_note": "Pressurized aerosol cans and paint tins may require hazardous waste handling.",
        "disposal_tip": "Rinse aluminum and steel cans. Crush only if accepted by your local recycling facility.",
    },
    {
        "id": 5,
        "key": "organic_waste",
        "display_name": "Organic Waste",
        "recyclability": "non_recyclable",
        "bin_color": "brown",
        "contamination_note": "Compostable, not curbside recyclable. Keep plastics, twist ties, and stickers out of organics.",
        "disposal_tip": "Dispose in a green/brown organics or home compost bin. Avoid sealing in non-compostable plastic bags.",
    },
    {
        "id": 6,
        "key": "electronic_waste",
        "display_name": "Electronic Waste",
        "recyclability": "conditional",
        "bin_color": "purple",
        "contamination_note": "Contains heavy metals and lithium batteries. Never place in curbside trash or standard recycling.",
        "disposal_tip": "Take to a certified e-waste drop-off point or retailer take-back program. Wipe personal data before recycling.",
    },
    {
        "id": 7,
        "key": "general_waste",
        "display_name": "General Waste",
        "recyclability": "non_recyclable",
        "bin_color": "black",
        "contamination_note": "Mixed or heavily contaminated items that cannot be processed in recycling streams.",
        "disposal_tip": "Use landfill/general waste only after checking whether components can be separated for recycling or composting.",
    },
    {
        "id": 8,
        "key": "other_recyclable",
        "display_name": "Other Recyclable Materials",
        "recyclability": "conditional",
        "bin_color": "teal",
        "contamination_note": "Includes clean textiles, rigid cartons, or specialty recyclables accepted only at designated facilities.",
        "disposal_tip": "Check local drop-off programs for items like Tetra Paks, clean clothing, scrap wood, or batteries.",
    },
    {
        "id": 9,
        "key": "other_non_recyclable",
        "display_name": "Other Non-Recyclable Materials",
        "recyclability": "non_recyclable",
        "bin_color": "gray",
        "contamination_note": "Includes composite packaging, styrofoam (EPS), diapers, ceramics, or hazardous items.",
        "disposal_tip": "Follow local hazardous or bulky waste guidelines. Avoid wish-cycling items that can contaminate entire batches.",
    },
]

CATEGORY_KEYS: List[str] = [c["key"] for c in WASTE_CATEGORIES]
CATEGORY_BY_KEY: Dict[str, WasteCategoryMeta] = {c["key"]: c for c in WASTE_CATEGORIES}
CATEGORY_BY_ID: Dict[int, WasteCategoryMeta] = {c["id"]: c for c in WASTE_CATEGORIES}
NUM_CLASSES: int = len(WASTE_CATEGORIES)


def is_recyclable_label(recyclability: str) -> bool:
    """Return True only when the material is unconditionally recyclable."""
    return recyclability == "recyclable"
