# Wyszukiwarka Zajęć Sportowo-Rekreacyjnych

Aplikacja webowa napisana w **Pythonie** (FastAPI + SQLAlchemy + Jinja2) do wyszukiwania i filtrowania zajęć sportowych.

---

## Szybki start

### 1. Wymagania

- Python 3.10+

### 2. Instalacja

```bash
# Klonuj / rozpakuj projekt, wejdź do folderu
cd sports_finder

# Utwórz środowisko wirtualne
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows

# Zainstaluj zależności
pip install -r requirements.txt
```

### 3. Wypełnij bazę danych przykładowymi danymi

```bash
python scripts/seed_data.py
```

### 4. Uruchom serwer

```bash
uvicorn main:app --reload
```

Aplikacja dostępna pod: **http://localhost:8000**

---

## Funkcjonalności

| Funkcja | Endpoint / URL |
|---|---|
| Strona główna | `GET /` |
| Wyszukiwanie zajęć | `GET /szukaj?q=joga&city=Gdańsk` |
| Szczegóły zajęć | `GET /zajecia/{id}` |
| REST API – lista | `GET /api/v1/activities` |
| REST API – meta (filtry) | `GET /api/v1/activities/meta` |
| REST API – szczegóły | `GET /api/v1/activities/{id}` |
| Dokumentacja Swagger | `GET /docs` |

### Parametry filtrowania (API i UI)

| Parametr | Opis | Przykład |
|---|---|---|
| `q` | Szukana fraza (nazwa, opis, kategoria) | `?q=joga` |
| `city` | Miasto | `?city=Gdańsk` |
| `level` | Poziom: `beginner`, `intermediate`, `advanced`, `all_levels` | `?level=beginner` |
| `price_min` | Minimalna cena (zł) | `?price_min=50` |
| `price_max` | Maksymalna cena (zł) | `?price_max=100` |
| `category_id` | ID kategorii (z endpointu `/meta`) | `?category_id=1` |
| `page` | Strona wyników (domyślnie 1) | `?page=2` |

---

## Struktura projektu

```
sports_finder/
├── main.py                        # Punkt wejścia FastAPI
├── requirements.txt
├── .env                           # Konfiguracja (baza danych, tryb debug)
├── app/
│   ├── core/
│   │   ├── config.py              # Ustawienia aplikacji
│   │   └── database.py            # Inicjalizacja SQLAlchemy
│   ├── models/
│   │   ├── activity.py            # Model zajęć (ORM)
│   │   ├── category.py            # Model kategorii
│   │   └── location.py            # Model lokalizacji
│   ├── schemas/
│   │   └── schemas.py             # Pydantic – walidacja i serializacja
│   ├── repositories/
│   │   └── activity_repository.py # Warstwa dostępu do danych
│   ├── services/
│   │   └── activity_service.py    # Logika biznesowa
│   ├── api/
│   │   └── routes/
│   │       ├── activities.py      # REST API endpoints
│   │       └── ui.py              # Trasy HTML (Jinja2)
│   ├── templates/                 # Szablony HTML (Bootstrap 5)
│   └── static/                    # CSS i JS
├── scripts/
│   └── seed_data.py               # Dane przykładowe (25 zajęć)
└── tests/
    └── test_api.py                # Testy jednostkowe i integracyjne
```

---

## Uruchamianie testów

```bash
pytest tests/ -v
```

---

## Zmiana bazy danych na PostgreSQL

W pliku `.env` zmień:

```
DATABASE_URL="postgresql://user:password@localhost/sports_finder"
```

i zainstaluj: `pip install psycopg2-binary`
