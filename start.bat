@echo off
title SportFinder
cd /d "%~dp0"

echo.
echo  ==========================================
echo   SportFinder
echo  ==========================================
echo.

if not exist ".venv\Scripts\activate.bat" (
    echo  [1/3] Tworze srodowisko wirtualne...
    py -3.12 -m venv .venv
    if errorlevel 1 (
        echo  BLAD: nie znaleziono Pythona 3.12
        pause
        exit /b 1
    )
    echo  [2/3] Instaluje zaleznosci...
    py -3.12 -m pip install -r requirements.txt --quiet
    if errorlevel 1 (
        echo  BLAD: instalacja nie powiodla sie
        pause
        exit /b 1
    )
    echo  [3/3] Wypelniam baze danych...
    .venv\Scripts\python scripts\seed_data.py
    echo.
)

call .venv\Scripts\activate.bat

if not exist "sports_finder.db" (
    echo  Wypelniam baze danych...
    python scripts\seed_data.py
)

echo  Srodowisko: OK
echo  Baza danych: sports_finder.db
echo.
echo  Adres aplikacji: http://127.0.0.1:8000
echo  Dokumentacja:    http://127.0.0.1:8000/docs
echo.
echo  Zatrzymaj serwer: CTRL+C
echo  ==========================================
echo.

uvicorn main:app --reload
