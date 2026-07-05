import math
from typing import Optional
from fastapi import APIRouter, Depends, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.core.database import get_db
from app.models.activity import Activity, LevelEnum
from app.models.category import Category
from app.models.location import Location
from app.schemas.schemas import ActivityFilter, ActivityOut, PaginatedActivities

router = APIRouter(tags=["ui"])
templates = Jinja2Templates(directory="app/templates")


def _get_meta(db: Session) -> dict:
    """Pobiera dane do wypełnienia filtrów (miasta, kategorie, poziomy)."""
    cities = [r[0] for r in db.query(Location.city).distinct().order_by(Location.city).all()]
    categories = db.query(Category).order_by(Category.name).all()
    return {
        "cities": cities,
        "categories": categories,
        "levels": [{"value": l.value, "label": l.label_pl} for l in LevelEnum],
    }


def _search(db: Session, filters: ActivityFilter) -> PaginatedActivities:
    """Wyszukuje zajęcia wg filtrów, zwraca paginowany wynik."""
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
    pages = max(1, math.ceil(total / filters.per_page))

    return PaginatedActivities(
        items=[ActivityOut.model_validate(a) for a in items],
        total=total,
        page=filters.page,
        per_page=filters.per_page,
        pages=pages,
    )


@router.get("/", response_class=HTMLResponse)
def index(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "meta": _get_meta(db)},
    )


@router.get("/szukaj", response_class=HTMLResponse)
def search_page(
    request: Request,
    q: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    level: Optional[LevelEnum] = Query(None),
    price_min: Optional[float] = Query(None),
    price_max: Optional[float] = Query(None),
    category_id: Optional[int] = Query(None),
    page: int = Query(1, ge=1),
    db: Session = Depends(get_db),
):
    filters = ActivityFilter(
        q=q, city=city, level=level,
        price_min=price_min, price_max=price_max,
        category_id=category_id, page=page,
    )
    results = _search(db, filters)
    return templates.TemplateResponse(
        "search.html",
        {
            "request": request,
            "results": results,
            "filters": filters,
            "meta": _get_meta(db),
            "query_params": request.query_params,
        },
    )


@router.get("/zajecia/{activity_id}", response_class=HTMLResponse)
def activity_detail(request: Request, activity_id: int, db: Session = Depends(get_db)):
    activity = (
        db.query(Activity)
        .join(Activity.category)
        .join(Activity.location)
        .filter(Activity.id == activity_id)
        .first()
    )
    if not activity:
        return templates.TemplateResponse(
            "404.html", {"request": request}, status_code=404
        )
    return templates.TemplateResponse(
        "detail.html",
        {"request": request, "activity": ActivityOut.model_validate(activity)},
    )
