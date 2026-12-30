"""Shared Pydantic schemas."""

from pydantic import BaseModel


class MessageResponse(BaseModel):
    message: str


class HealthResponse(BaseModel):
    status: str
    app: str
    version: str
    database: str
    model_loaded: bool
    model_status: str
