from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from uuid import UUID


class BookingCreate(BaseModel):
    resource_id: UUID
    customer_email: EmailStr
    start_time: datetime
    end_time: datetime


class BookingOut(BaseModel):
    id: UUID
    resource_id: str
    customer_email: EmailStr
    start_time: datetime
    end_time: datetime
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
