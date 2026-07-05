from typing import Optional, List
from pydantic import BaseModel, Field
from app.models.activity import LevelEnum


class CategoryOut(BaseModel):
    id: int
    name: str
    icon: str

    class Config:
        from_attributes = True


class LocationOut(BaseModel):
    id: int
    city: str
    district: Optional[str] = None
    address: str
    full_address: str

    class Config:
        from_attributes = True


class ActivityOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    instructor: Optional[str]
    schedule: str
    price_min: float
    price_max: float
    price_display: str
    spots_total: int
    spots_available: int
    spots_status: str
    level: LevelEnum
    level_label: str
    category: CategoryOut
    location: LocationOut

    class Config:
        from_attributes = True


class ActivityFilter(BaseModel):
    q: Optional[str] = Field(None)
    city: Optional[str] = Field(None)
    level: Optional[LevelEnum] = Field(None)
    price_min: Optional[float] = Field(None, ge=0)
    price_max: Optional[float] = Field(None, ge=0)
    category_id: Optional[int] = Field(None)
    page: int = Field(1, ge=1)
    per_page: int = Field(12, ge=1, le=50)


class PaginatedActivities(BaseModel):
    items: List[ActivityOut]
    total: int
    page: int
    per_page: int
    pages: int
