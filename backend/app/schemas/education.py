"""Recycling education response schemas."""

from pydantic import BaseModel, ConfigDict


class RecyclingRuleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category_key: str
    region: str
    recyclability: str
    bin_color: str
    instructions: str
    contamination_warning: str
    environmental_fact: str
