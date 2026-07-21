# Przegląd architektury

## Komponenty

- **`firmware/`** - kod działający na mikrokontrolerze podłączonym do
  rośliny. Odczytuje czujniki (nawadnianie, wilgotność, temperatura,
  nasłonecznienie) i wysyła odczyt POST-em mniej więcej co 30 minut.
- **`backend/`** - jedna aplikacja Flask, która jest jednocześnie:
  - **API**, z którym rozmawia firmware (a później aplikacja Flutter)
    (`backend/app/api/`), oraz
  - **dashboardem webowym**, który ogląda człowiek w przeglądarce
    (`backend/app/web/`), renderowanym po stronie serwera przy pomocy
    szablonów Jinja.
  Obie części współdzielą jedną bazę danych (teraz SQLite, wymienialną na
  PostgreSQL przez zmienną `DATABASE_URL`) poprzez modele SQLAlchemy w
  `backend/app/models/`.
- **`mobile/`** - przyszła aplikacja Flutter, o tym samym celu co dashboard
  webowy, ale na urządzenia mobilne. Rozmawia z tymi samymi endpointami
  `backend/app/api/`.

## Przepływ żądań

```
[urządzenie firmware]                                 [przeglądarka użytkownika]
      |                                                      |
      | POST /api/v1/readings                                | GET /  (dashboard)
      | (spakowane bajty intów, patrz data-format.md)         |
      v                                                      v
   backend/app/api/  ------->  backend/app/models/  <-------  backend/app/web/
   (parsing.py dekoduje            (SQLAlchemy,               (renderuje
    bajty, auth.py sprawdza         SQLite/Postgres)           templates/*.html)
    api_key urządzenia)
```

## Dlaczego jedna aplikacja Flask zamiast osobnych serwisów

API i dashboard webowy to dwa blueprinty wewnątrz jednego projektu Flask,
a nie dwa osobne serwisy. Przy projekcie tej wielkości utrzymuje to prosty
deployment i lokalny development (jeden proces, jeden `requirements.txt`,
jedno połączenie z bazą danych), a jednocześnie zachowuje czysty podział
odpowiedzialności w kodzie (`app/api/` vs `app/web/`), więc rozdzielenie ich
na osobne serwisy w przyszłości - jeśli w ogóle będzie potrzebne - nie
wymagałoby przepisywania kodu od zera.
