# Plant Vitals Tracker

System do monitorowania kondycji roślin: urządzenie z mikrokontrolerem
mierzy nawadnianie, wilgotność, temperaturę i nasłonecznienie rośliny i
wysyła odczyty do backendu Flask, który je zapisuje i wyświetla na
dashboardzie webowym (a docelowo także w aplikacji mobilnej Flutter).

Nowy w projekcie? Zacznij od [`ONBOARDING.md`](ONBOARDING.md), a potem
przeczytaj [`docs/architecture.md`](docs/architecture.md).

## Struktura

- [`firmware/`](firmware/README.md) - kod mikrokontrolera
- [`backend/`](backend) - API Flask + dashboard webowy (jeden projekt) oraz modele bazy danych
- [`mobile/`](mobile/README.md) - przyszła aplikacja Flutter
- [`docs/`](docs) - notatki o architekturze oraz kontrakt formatu danych firmware↔backend

## Uruchomienie backendu lokalnie

```
cd backend
pip install -r requirements.txt
cp .env.example .env
flask --app wsgi run --debug
```
