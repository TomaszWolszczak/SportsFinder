"""
Testy – uruchom: pytest tests/ -v
"""
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.models.category import Category
from app.models.location import Location
from app.models.activity import Activity, LevelEnum

# Baza testowa w pamięci RAM
test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=test_engine)
Base.metadata.create_all(bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


from main import app  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

# ── Dane testowe ───────────────────────────────────────────────────────────────
db = TestingSessionLocal()
if db.query(Category).count() == 0:
    cat_yoga = Category(name="Joga", icon="🧘")
    cat_swim = Category(name="Pływanie", icon="🏊")
    db.add_all([cat_yoga, cat_swim])
    db.flush()

    loc_gdansk = Location(city="Gdańsk", district="Wrzeszcz", address="ul. Testowa 1")
    loc_gdynia = Location(city="Gdynia", district="Centrum", address="ul. Morska 2")
    db.add_all([loc_gdansk, loc_gdynia])
    db.flush()

    db.add_all([
        Activity(name="Hatha Joga", description="Spokojna joga", schedule="Pon 18:00",
                 price_min=60, price_max=60, spots_total=15, spots_available=10,
                 level=LevelEnum.beginner, category=cat_yoga, location=loc_gdansk),
        Activity(name="Vinyasa Joga", description="Dynamiczna joga", schedule="Wt 19:00",
                 price_min=80, price_max=80, spots_total=10, spots_available=5,
                 level=LevelEnum.intermediate, category=cat_yoga, location=loc_gdynia),
        Activity(name="Aqua Aerobik", description="Ćwiczenia w wodzie", schedule="Sob 10:00",
                 price_min=40, price_max=40, spots_total=20, spots_available=15,
                 level=LevelEnum.all_levels, category=cat_swim, location=loc_gdansk),
        Activity(name="Pływanie zaawansowane", description="Technika kraula", schedule="Czw 07:00",
                 price_min=100, price_max=120, spots_total=8, spots_available=2,
                 level=LevelEnum.advanced, category=cat_swim, location=loc_gdynia),
    ])
    db.commit()
db.close()


# ── Testy API ──────────────────────────────────────────────────────────────────

def test_lista_wszystkich():
    r = client.get("/api/v1/activities")
    assert r.status_code == 200
    assert r.json()["total"] == 4

def test_wyszukiwanie_po_nazwie():
    r = client.get("/api/v1/activities?q=joga")
    assert r.status_code == 200
    assert r.json()["total"] == 2

def test_filtr_miasto():
    r = client.get("/api/v1/activities?city=Gda%C5%84sk")
    assert r.status_code == 200
    assert r.json()["total"] == 2

def test_filtr_poziom():
    r = client.get("/api/v1/activities?level=beginner")
    assert r.status_code == 200
    assert r.json()["total"] == 1

def test_filtr_cena():
    r = client.get("/api/v1/activities?price_min=70&price_max=90")
    assert r.status_code == 200
    assert r.json()["items"][0]["name"] == "Vinyasa Joga"

def test_filtry_laczone():
    r = client.get("/api/v1/activities?city=Gdynia&level=advanced")
    assert r.status_code == 200
    assert r.json()["total"] == 1

def test_paginacja():
    r = client.get("/api/v1/activities?per_page=2&page=1")
    assert r.status_code == 200
    assert len(r.json()["items"]) == 2

def test_szczegoly_zajec():
    first_id = client.get("/api/v1/activities").json()["items"][0]["id"]
    r = client.get(f"/api/v1/activities/{first_id}")
    assert r.status_code == 200
    assert "price_display" in r.json()

def test_404():
    r = client.get("/api/v1/activities/999999")
    assert r.status_code == 404

def test_meta():
    r = client.get("/api/v1/activities/meta")
    assert r.status_code == 200
    assert "Gdańsk" in r.json()["cities"]

def test_strona_glowna():
    r = client.get("/")
    assert r.status_code == 200
    assert "SportFinder" in r.text

def test_strona_wyszukiwania():
    r = client.get("/szukaj?q=joga")
    assert r.status_code == 200
    assert "Joga" in r.text
