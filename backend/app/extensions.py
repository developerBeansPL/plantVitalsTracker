# "Rozszerzenia" Flaska (dodatki firm trzecich) mieszkają tutaj jako gołe
# instancje, tworzone raz, a potem podłączane do prawdziwej aplikacji
# wewnątrz create_app() (patrz app/__init__.py) przez wywołanie
# .init_app(app).
#
# Dlaczego nie stworzyć ich bezpośrednio w __init__.py? Bo nasze modele
# (app/models/*.py) muszą importować `db`, żeby zdefiniować swoje tabele,
# a __init__.py samo importuje blueprinty, które importują modele -
# trzymanie `db` w osobnym pliku pozwala uniknąć importu cyklicznego.
#
#   db             -> SQLAlchemy: pozwala definiować klasy Pythona (modele),
#                      które odwzorowują tabele bazy danych, zamiast pisać
#                      wszędzie surowy SQL.
#   migrate        -> Flask-Migrate: generuje i uruchamia migracje bazy
#                      danych (zwersjonowane skrypty aktualizujące schemat)
#                      przy zmianie naszych modeli.
#   login_manager  -> Flask-Login: obsługuje "kto jest aktualnie zalogowanym
#                      użytkownikiem" dla dashboardu webowego.
#   csrf           -> Flask-WTF: chroni formularze HTML (np. login.html)
#                      przed CSRF. Blueprint `api` jest z tego wyłączony w
#                      create_app(), bo rozmawiają z nim maszyny (firmware,
#                      Flutter) bez sesji przeglądarki i tokenu CSRF.

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
csrf = CSRFProtect()

# Endpoint (blueprint.funkcja), na który Flask-Login przekieruje
# niezalogowanego użytkownika próbującego wejść na widok chroniony
# @login_required (np. przyszły dashboard).
login_manager.login_view = "web.login"
