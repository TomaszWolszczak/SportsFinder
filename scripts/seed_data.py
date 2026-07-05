"""
Skrypt wypełniający bazę danych przykładowymi danymi.
Uruchom: python scripts/seed_data.py
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.core.database import SessionLocal, init_db
from app.models.category import Category
from app.models.location import Location
from app.models.activity import Activity, LevelEnum


CATEGORIES = [
    Category(name="Joga", icon="🧘"),
    Category(name="Pływanie", icon="🏊"),
    Category(name="Siłownia", icon="💪"),
    Category(name="Taniec", icon="💃"),
    Category(name="Sztuki walki", icon="🥋"),
    Category(name="Rower", icon="🚴"),
    Category(name="Bieganie", icon="🏃"),
    Category(name="Pilates", icon="🤸"),
    Category(name="Crossfit", icon="🏋️"),
    Category(name="Sporty wodne", icon="🏄"),
]

LOCATIONS = [
    Location(city="Gdańsk",    district="Wrzeszcz",   address="ul. Grunwaldzka 12"),
    Location(city="Gdańsk",    district="Śródmieście", address="ul. Długa 8"),
    Location(city="Gdańsk",    district="Oliwa",       address="al. Grunwaldzka 340"),
    Location(city="Gdańsk",    district="Przymorze",   address="ul. Kołobrzeska 41"),
    Location(city="Gdynia",    district="Centrum",     address="ul. Świętojańska 55"),
    Location(city="Gdynia",    district="Orłowo",      address="ul. Orłowska 3"),
    Location(city="Sopot",     district="Centrum",     address="ul. Bohaterów Monte Cassino 14"),
    Location(city="Sopot",     district="Dolny",       address="ul. Zamkowa Góra 2"),
    Location(city="Wejherowo", district="Centrum",     address="ul. Sobieskiego 10"),
    Location(city="Tczew",     district="Centrum",     address="ul. Wojska Polskiego 3"),
]

ACTIVITIES_RAW = [
    # Joga
    dict(name="Hatha Joga dla Początkujących", description="Spokojne, klasyczne asany idealne na start. Nauczysz się prawidłowego oddechu i podstawowych pozycji.", instructor="Anna Kowalska", schedule="Pon/Śr 18:00–19:30", price_min=60, price_max=60, spots_total=15, spots_available=8, level=LevelEnum.beginner, cat="Joga", loc=0),
    dict(name="Joga Dynamiczna (Vinyasa)", description="Płynne sekwencje połączone z oddechem. Intensywna praktyka dla osób z doświadczeniem.", instructor="Marek Wiśniewski", schedule="Wt/Czw 07:00–08:30", price_min=70, price_max=70, spots_total=12, spots_available=3, level=LevelEnum.intermediate, cat="Joga", loc=2),
    dict(name="Joga Restoratywna – Relaks", description="Głęboka regeneracja ciała. Używamy podpórek i kocyków.", instructor="Zofia Pawlak", schedule="Pt 19:00–20:30", price_min=55, price_max=55, spots_total=10, spots_available=10, level=LevelEnum.all_levels, cat="Joga", loc=6),
    dict(name="Ashtanga Joga", description="Tradycyjna, wymagająca seria dla zaawansowanych praktykujących.", instructor="Piotr Nowak", schedule="Sob 08:00–10:00", price_min=80, price_max=80, spots_total=10, spots_available=1, level=LevelEnum.advanced, cat="Joga", loc=1),
    # Pływanie
    dict(name="Nauka Pływania dla Dorosłych", description="Kurs nauki pływania od podstaw. Mała grupa, pełne bezpieczeństwo.", instructor="Karolina Bąk", schedule="Pon/Śr/Pt 06:30–07:30", price_min=120, price_max=150, spots_total=8, spots_available=5, level=LevelEnum.beginner, cat="Pływanie", loc=3),
    dict(name="Trening Pływacki – Doskonalenie Techniki", description="Praca nad techniką kraula i grzbietu. Trening z analizą wideo.", instructor="Tomasz Dąbrowski", schedule="Wt/Czw 19:00–20:30", price_min=140, price_max=140, spots_total=10, spots_available=4, level=LevelEnum.intermediate, cat="Pływanie", loc=4),
    dict(name="Aqua Aerobik", description="Ćwiczenia w wodzie na muzyce. Świetne dla stawów!", instructor="Marta Zielińska", schedule="Sob/Nd 10:00–11:00", price_min=45, price_max=45, spots_total=20, spots_available=12, level=LevelEnum.all_levels, cat="Pływanie", loc=3),
    # Siłownia
    dict(name="Personal Training – Sylwetka", description="Indywidualny trening pod konkretny cel – redukcja tkanki tłuszczowej lub masa mięśniowa.", instructor="Krzysztof Mazur", schedule="Elastyczny – po umówieniu", price_min=120, price_max=180, spots_total=1, spots_available=1, level=LevelEnum.all_levels, cat="Siłownia", loc=0),
    dict(name="Trening Siłowy w Grupie", description="Trening oparty na wielostawowych ćwiczeniach z wolnymi ciężarami.", instructor="Rafał Szymański", schedule="Pon/Śr/Pt 17:00–18:30", price_min=80, price_max=100, spots_total=8, spots_available=2, level=LevelEnum.intermediate, cat="Siłownia", loc=1),
    # Taniec
    dict(name="Salsa dla Początkujących", description="Gorące rytmy i radość tańca! Kurs od zera, pary nie są wymagane.", instructor="Carlos Mendoza", schedule="Wt/Czw 20:00–21:30", price_min=90, price_max=90, spots_total=20, spots_available=14, level=LevelEnum.beginner, cat="Taniec", loc=6),
    dict(name="Bachata – Poziom Zaawansowany", description="Skomplikowane figury, wyraźna technika, praca nad stylem.", instructor="Maria Santos", schedule="Sob 18:00–20:00", price_min=100, price_max=100, spots_total=16, spots_available=7, level=LevelEnum.advanced, cat="Taniec", loc=6),
    dict(name="Taniec Nowoczesny – Hip Hop", description="Ekspresja przez ruch. Choreografie do popularnej muzyki.", instructor="Dominika Lewandowska", schedule="Śr 17:00–18:30", price_min=70, price_max=70, spots_total=18, spots_available=9, level=LevelEnum.intermediate, cat="Taniec", loc=4),
    # Sztuki walki
    dict(name="Karate Kyokushin – Dzieci i Dorośli", description="Dyscyplina, szacunek i kondycja. Treningi dla wszystkich grup wiekowych.", instructor="Sensei Marek Krawczyk", schedule="Pon/Śr/Pt 18:00–19:30", price_min=80, price_max=80, spots_total=25, spots_available=11, level=LevelEnum.all_levels, cat="Sztuki walki", loc=8),
    dict(name="BJJ – Brazylijskie Ju-Jitsu", description="Parterre i poddania. Trening techniczny skupiony na walce w parterze.", instructor="João Silva", schedule="Wt/Czw 19:30–21:00", price_min=110, price_max=110, spots_total=14, spots_available=0, level=LevelEnum.intermediate, cat="Sztuki walki", loc=0),
    dict(name="Samoobrona dla Kobiet", description="Praktyczne techniki samoobrony w realistycznych sytuacjach.", instructor="Agnieszka Wróbel", schedule="Sob 11:00–12:30", price_min=60, price_max=60, spots_total=15, spots_available=6, level=LevelEnum.beginner, cat="Sztuki walki", loc=5),
    # Rower
    dict(name="Spinning – Intensywny Trening Rowerowy", description="Trening cardio na rowerze stacjonarnym. Spalisz kalorie w rytm muzyki!", instructor="Joanna Kamińska", schedule="Pon/Śr/Pt 06:00–07:00", price_min=35, price_max=35, spots_total=20, spots_available=15, level=LevelEnum.all_levels, cat="Rower", loc=2),
    dict(name="Jazda MTB – Trasy Terenowe", description="Grupowe wyjazdy w teren. Poznaj trasy w okolicach Trójmiasta.", instructor="Bartosz Kowalczyk", schedule="Nd 09:00 – cały dzień", price_min=30, price_max=50, spots_total=12, spots_available=7, level=LevelEnum.intermediate, cat="Rower", loc=5),
    # Bieganie
    dict(name="Trening Biegowy dla Początkujących", description="Program Run/Walk dla osób startujących z bieganiem. Cel: pierwsze 5 km!", instructor="Ewa Michalska", schedule="Wt/Czw 18:30", price_min=0, price_max=0, spots_total=30, spots_available=18, level=LevelEnum.beginner, cat="Bieganie", loc=3),
    dict(name="Trening Biegowy – Półmaraton", description="Intensywny blok treningowy do półmaratonu. 12-tygodniowy plan.", instructor="Adam Nowakowski", schedule="Sob 07:30", price_min=50, price_max=50, spots_total=20, spots_available=5, level=LevelEnum.advanced, cat="Bieganie", loc=6),
    # Pilates
    dict(name="Pilates na Macie", description="Ćwiczenia wzmacniające głęboki gorset mięśniowy. Lepsza postawa i mniej bólu pleców.", instructor="Katarzyna Jankowska", schedule="Pon/Śr 10:00–11:00", price_min=65, price_max=65, spots_total=12, spots_available=8, level=LevelEnum.all_levels, cat="Pilates", loc=7),
    dict(name="Pilates na Reformerze", description="Trening z wykorzystaniem maszyny Reformer. Zaawansowana praca z ciałem.", instructor="Natalia Adamczyk", schedule="Wt/Czw 16:00–17:00", price_min=110, price_max=130, spots_total=6, spots_available=2, level=LevelEnum.intermediate, cat="Pilates", loc=1),
    # Crossfit
    dict(name="CrossFit – WOD Codzienny", description="Trening funkcjonalny zmieniany każdego dnia. Sprawność, siła, wytrzymałość.", instructor="Przemek Ostrowski", schedule="Codziennie 06:00 / 17:30 / 19:00", price_min=100, price_max=130, spots_total=20, spots_available=6, level=LevelEnum.intermediate, cat="Crossfit", loc=9),
    dict(name="CrossFit – Intro Pack", description="Kurs wdrożeniowy dla nowych osób. 8 sesji nauki techniki.", instructor="Przemek Ostrowski", schedule="Sob/Nd 10:00–12:00", price_min=180, price_max=180, spots_total=10, spots_available=4, level=LevelEnum.beginner, cat="Crossfit", loc=9),
    # Sporty wodne
    dict(name="Windsurfing – Kurs Podstawowy", description="Nauka żeglowania na desce z żaglem na zatoczce gdyńskiej.", instructor="Sebastian Rybacki", schedule="Lip-Sie Sob/Nd 10:00–14:00", price_min=250, price_max=300, spots_total=8, spots_available=3, level=LevelEnum.beginner, cat="Sporty wodne", loc=4),
    dict(name="Kitesurfing – Poziom 1", description="Pierwsze loty z latawcem nad wodą. Kurs certyfikowany IKO.", instructor="Łukasz Morski", schedule="Lip-Sie, po umówieniu", price_min=400, price_max=450, spots_total=4, spots_available=2, level=LevelEnum.beginner, cat="Sporty wodne", loc=5),
]


def seed():
    init_db()
    db = SessionLocal()
    try:
        if db.query(Category).count() > 0:
            print("Baza danych już zawiera dane. Pominięto seedowanie.")
            return

        # Insert categories
        cat_map = {}
        for c in CATEGORIES:
            db.add(c)
        db.flush()
        for c in db.query(Category).all():
            cat_map[c.name] = c

        # Insert locations
        loc_list = []
        for loc in LOCATIONS:
            db.add(loc)
        db.flush()
        for i, loc in enumerate(db.query(Location).order_by(Location.id).all()):
            loc_list.append(loc)

        # Insert activities
        for raw in ACTIVITIES_RAW:
            activity = Activity(
                name=raw["name"],
                description=raw["description"],
                instructor=raw.get("instructor"),
                schedule=raw["schedule"],
                price_min=raw["price_min"],
                price_max=raw["price_max"],
                spots_total=raw["spots_total"],
                spots_available=raw["spots_available"],
                level=raw["level"],
                category=cat_map[raw["cat"]],
                location=loc_list[raw["loc"]],
            )
            db.add(activity)

        db.commit()
        print(f"✅ Dodano {len(CATEGORIES)} kategorii, {len(LOCATIONS)} lokalizacji, {len(ACTIVITIES_RAW)} zajęć.")
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


if __name__ == "__main__":
    seed()
