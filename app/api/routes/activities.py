import math
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.core.database import get_db
from app.models.activity import Activity, LevelEnum
from app.models.category import Category
from app.models.location import Location
from app.schemas.schemas import ActivityFilter, PaginatedActivities, ActivityOut

router = APIRouter(prefix="/api/v1/activities", tags=["activities"])


def _search(db: Session, filters: ActivityFilter):
    """Buduje zapytanie z filtrami i zwraca (lista zajęć, łączna liczba)."""
    q = db.query(Activity).join(Activity.category).join(Activity.location)

    if filters.q:
        term = f"%{filters.q}%"
        q = q.filter(or_(
            Activity.name.ilike(term),
            Activity.description.ilike(term),
            Category.name.ilike(term),
        ))
    if filters.city:
        q = q.filter(Location.city.ilike(f"%{filters.city}%"))
    if filters.level:
        q = q.filter(Activity.level == filters.level)
    if filters.price_min is not None:
        q = q.filter(Activity.price_max >= filters.price_min)
    if filters.price_max is not None:
        q = q.filter(Activity.price_min <= filters.price_max)
    if filters.category_id is not None:
        q = q.filter(Activity.category_id == filters.category_id)

    total = q.count()
    offset = (filters.page - 1) * filters.per_page
    items = q.order_by(Activity.name).offset(offset).limit(filters.per_page).all()
    return items, total


@router.get("", response_model=PaginatedActivities)
def list_activities(
    q: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    level: Optional[LevelEnum] = Query(None),
    price_min: Optional[float] = Query(None, ge=0),
    price_max: Optional[float] = Query(None, ge=0),
    category_id: Optional[int] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(12, ge=1, le=50),
    db: Session = Depends(get_db),
):
    filters = ActivityFilter(
        q=q, city=city, level=level,
        price_min=price_min, price_max=price_max,
        category_id=category_id, page=page, per_page=per_page,
    )
    items, total = _search(db, filters)
    pages = max(1, math.ceil(total / filters.per_page))
    return PaginatedActivities(
        items=[ActivityOut.model_validate(a) for a in items],
        total=total,
        page=filters.page,
        per_page=filters.per_page,
        pages=pages,
    )


@router.get("/meta")
def get_meta(db: Session = Depends(get_db)):
    cities = [r[0] for r in db.query(Location.city).distinct().order_by(Location.city).all()]
    categories = db.query(Category).order_by(Category.name).all()
    return {
        "cities": cities,
        "categories": [{"id": c.id, "name": c.name, "icon": c.icon} for c in categories],
        "levels": [{"value": l.value, "label": l.label_pl} for l in LevelEnum],
    }


@router.get("/{activity_id}", response_model=ActivityOut)
def get_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = (
        db.query(Activity)
        .join(Activity.category)
        .join(Activity.location)
        .filter(Activity.id == activity_id)
        .first()
    )
    if not activity:
        raise HTTPException(status_code=404, detail="Nie znaleziono zajęć")
    return ActivityOut.model_validate(activity)
