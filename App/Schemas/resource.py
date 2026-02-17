from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


class ResourceBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    price_per_hour: Decimal = Field(..., gt=0)
    capacity: Optional[int] = Field(default=None, gt=0)


class ResourceCreate(ResourceBase):
    pass


class ResourceUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=120)
    price_per_hour: Optional[Decimal] = Field(default=None, gt=0)
    capacity: Optional[int] = Field(default=None, gt=0)
    is_active: Optional[bool] = None


class ResourceOut(ResourceBase):
    id: UUID
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
