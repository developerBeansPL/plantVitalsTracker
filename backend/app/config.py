# Konfiguracja aplikacji Flask.
#
# Ustawienia czytamy ze zmiennych środowiskowych (z sensownymi wartościami
# domyślnymi lokalnie), zamiast wpisywać je na sztywno w kodzie - dzięki
# temu dokładnie ten sam kod może działać na SQLite na laptopie i na
# PostgreSQL na produkcji - zmienia się tylko zmienna DATABASE_URL. Patrz
# .env.example po listę zmiennych, których oczekuje ten plik.
#
# Formaty SQLALCHEMY_DATABASE_URI, dla przypomnienia:
#   SQLite (domyślnie, dev lokalny):  sqlite:///instance/plant_vitals.db
#   PostgreSQL (docelowo):            postgresql://user:password@host:5432/dbname

import os

basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///" + os.path.join(basedir, "instance", "plant_vitals.db"),
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
