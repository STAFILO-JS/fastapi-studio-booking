from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from App.DB.session import get_db
from App.Models.resource import Resource
from App.Schemas.resource import ResourceCreate, ResourceUpdate, ResourceOut

from sqlalchemy import select
import uuid

router = APIRouter(prefix="/resources", tags=["resources"])


@router.post("", response_model=ResourceOut)
def create_resource(payload: ResourceCreate, db: Session = Depends(get_db)):
    r = Resource(
        name=payload.name,
        price_per_hour=payload.price_per_hour,
        capacity=payload.capacity,
        is_active=True,
    )
    db.add(r)
    db.commit()
    db.refresh(r)
    return r


@router.get("", response_model=list[ResourceOut])
def list_resources(
    active: bool = Query(default=True),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    stmt = select(Resource)
    if active:
        stmt = stmt.where(Resource.is_active.is_(True))
    stmt = stmt.order_by(Resource.created_at.desc()).limit(limit).offset(offset)
    return list(db.scalars(stmt).all())


@router.get("/{resource_id}", response_model=ResourceOut)
def get_resource(resource_id: str, db: Session = Depends(get_db)):
    try:
        rid = uuid.UUID(resource_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid resource_id")

    r = db.get(Resource, rid)
    if not r:
        raise HTTPException(status_code=404, detail="Resource not found")
    return r


@router.patch("/{resource_id}", response_model=ResourceOut)
def update_resource(resource_id: str, payload: ResourceUpdate, db: Session = Depends(get_db)):
    try:
        rid = uuid.UUID(resource_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid resource_id")

    r = db.get(Resource, rid)
    if not r:
        raise HTTPException(status_code=404, detail="Resource not found")

    if payload.name is not None:
        r.name = payload.name
    if payload.price_per_hour is not None:
        r.price_per_hour = payload.price_per_hour
    if payload.capacity is not None:
        r.capacity = payload.capacity
    if payload.is_active is not None:
        r.is_active = payload.is_active

    db.add(r)
    db.commit()
    db.refresh(r)
    return r


@router.delete("/{resource_id}", response_model=ResourceOut)
def deactivate_resource(resource_id: str, db: Session = Depends(get_db)):
    try:
        rid = uuid.UUID(resource_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid resource_id")

    r = db.get(Resource, rid)
    if not r:
        raise HTTPException(status_code=404, detail="Resource not found")

    r.is_active = False
    db.add(r)
    db.commit()
    db.refresh(r)
    return r
