"""Analytics response schemas."""

from typing import List

from pydantic import BaseModel


class CategoryCount(BaseModel):
    category: str
    display_name: str
    count: int
    percentage: float


class TimeSeriesPoint(BaseModel):
    period: str
    total: int
    recyclable: int
    non_recyclable: int
    conditional: int


class AnalyticsSummaryResponse(BaseModel):
    total_analyzed: int
    recyclable_count: int
    non_recyclable_count: int
    conditional_count: int
    uncertain_count: int
    average_confidence: float
    material_distribution: List[CategoryCount]
    weekly_trend: List[TimeSeriesPoint]
    monthly_trend: List[TimeSeriesPoint]
