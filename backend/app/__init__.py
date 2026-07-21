# To jest "app factory" (fabryka aplikacji) dla naszej aplikacji Flask.
#
# Zamiast tworzyć aplikację Flask jako goły obiekt globalny (tak jak stary
# root app.py robił to przez `app = Flask(__name__)`), owijamy tworzenie
# w funkcję: create_app(). Po co? Bo dzięki temu możemy:
#   1. Budować aplikację inaczej dla testów niż dla prawdziwych uruchomień
#      (inna konfiguracja, np. jednorazowa baza testowa zamiast prawdziwego
#      pliku SQLite).
#   2. Zarejestrować blueprint API i blueprint webowy w jednym miejscu,
#      zamiast rozrzucać wywołania @app.route() po całym kodzie.
#
# Jeśli jesteś nowy we Flasku: "blueprint" to po prostu mini-aplikacja
# Flaska w środku aplikacji - grupa route'ów, którą podłączamy do głównej
# aplikacji. Mamy dwa:
#   - app.api  -> endpointy JSON/binarne używane przez mikrokontroler,
#                 a później przez aplikację mobilną Flutter.
#   - app.web  -> dashboard HTML oglądany przez człowieka w przeglądarce.
#
# wsgi.py (folder wyżej) to plik, który faktycznie wywołuje create_app(),
# żeby uruchomić serwer - to jego uruchamiasz.

from flask import Flask

from app.config import Config
from app.extensions import db, migrate, login_manager, csrf


def create_app(config_class: type = Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Rozszerzenia są tworzone raz (patrz extensions.py) i "podpinane"
    # do tej konkretnej instancji aplikacji tutaj.
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    from app.api import bp as api_bp
    from app.web import bp as web_bp

    app.register_blueprint(api_bp, url_prefix="/api/v1")
    app.register_blueprint(web_bp)

    # Blueprint API rozmawia z maszynami (firmware, docelowo Flutter),
    # które uwierzytelniają się kluczem API / tokenem, a nie sesją
    # przeglądarki - nie mają więc jak wysłać tokenu CSRF.
    csrf.exempt(api_bp)

    return app
