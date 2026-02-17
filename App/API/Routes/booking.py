import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select

from App.DB.session import get_db
from App.Models.booking import Booking
from App.Models.resource import Resource
from App.Schemas.booking import BookingCreate, BookingOut

router = APIRouter(prefix="/bookings", tags=["bookings"])


def overlap_exists(db: Session, resource_id, start_time, end_time) -> bool:
    stmt = (
        select(Booking.id)
        .where(
            Booking.resource_id == resource_id,
            Booking.status == "reserved",
            Booking.start_time < end_time,
            Booking.end_time > start_time,
        )
        .limit(1)
    )
    return db.scalar(stmt) is not None


@router.post("", response_model=BookingOut)
def create_booking(payload: BookingCreate, db: Session = Depends(get_db)):
    try:
        rid = uuid.UUID(payload.resource_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid resource_id")

    resource = db.get(Resource, rid)
    if not resource or not resource.is_active:
        raise HTTPException(status_code=404, detail="Resource not found or inactive")

    if payload.end_time <= payload.start_time:
        raise HTTPException(status_code=400, detail="end_time must be after start_time")

    if overlap_exists(db, rid, payload.start_time, payload.end_time):
        raise HTTPException(status_code=409, detail="Booking overlaps with an existing reservation")

    b = Booking(
        resource_id=rid,
        customer_email=str(payload.customer_email),
        start_time=payload.start_time,
        end_time=payload.end_time,
        status="reserved",
    )
    db.add(b)
    db.commit()
    db.refresh(b)
    return b


@router.get("", response_model=list[BookingOut])
def list_bookings(
    resource_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    stmt = select(Booking)
    if resource_id:
        stmt = stmt.where(Booking.resource_id == uuid.UUID(resource_id))
    if status:
        stmt = stmt.where(Booking.status == status)

    stmt = stmt.order_by(Booking.start_time.asc()).limit(limit).offset(offset)
    return list(db.scalars(stmt).all())
