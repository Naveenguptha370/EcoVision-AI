"""User preference Pydantic schemas."""

from typing import Literal

from pydantic import BaseModel, Field


class UserPreferences(BaseModel):
    preferred_camera: Literal["environment", "user"] = "environment"
    show_uncertainty_details: bool = True
    default_region: str = Field(default="Global Default", max_length=120)
    theme: Literal["light", "dark", "system"] = "light"
    items_per_page: int = Field(default=20, ge=5, le=100)
