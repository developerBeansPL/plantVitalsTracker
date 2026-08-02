# Do blueprintu API trafiają dwa różne rodzaje wywołujących, więc
# potrzebujemy dwóch rodzajów uwierzytelniania:
#
#   1. Urządzenia (firmware) - uwierzytelniane prostym, długożyjącym
#      api_key wysyłanym w nagłówku (np. "X-API-Key"), dopasowywanym do
#      Tracker.api_key. Bez procesu logowania: urządzenie nie potrafi
#      wpisać hasła.
#
#   2. Ludzie / aplikacja Flutter - uwierzytelniani zwykłym logowaniem
#      login+hasło, które wymienia dane logowania na sesję lub token,
#      tak samo jak logowanie do dashboardu webowego.
#
# Oba poniżej to dekoratory - funkcje, które "owijają" widok (funkcję
# route'a) i albo wpuszczają żądanie dalej, albo od razu zwracają błąd
# (np. 401 Unauthorized), zanim ciało widoku w ogóle się wykona.

import functools
from flask import request, jsonify, g
from app.extensions import db
from app.models import Tracker


def require_device_api_key(view_func):
    """Decorator for firmware endpoints."""

    @functools.wraps(view_func)
    def wrapper(*args, **kwargs):
        api_key = request.headers.get("X-API-Key")
        if not api_key:
            return jsonify({"error": "Missing X-API-Key header"}), 401

        stmt = db.select(Tracker).where(Tracker.api_key == api_key)
        tracker = db.session.scalar(stmt)

        if not tracker:
            return jsonify({"error": "Invalid API Key"}), 401

        g.tracker = tracker
        return view_func(*args, **kwargs)

    return wrapper


def require_user_token(view_func):
    """Dekorator dla endpointów wywoływanych przez zalogowanego użytkownika
    (np. przez aplikację Flutter).

    TODO:
    - sprawdź uwierzytelnienie użytkownika (sesja/token, analogicznie do
      logowania w dashboardzie webowym)
    - jeśli nieuwierzytelniony -> zwróć odpowiedź 401
    - jeśli uwierzytelniony -> wywołaj view_func(*args, **kwargs) i zwróć
      jego wynik
    """

    @functools.wraps(view_func)
    def wrapper(*args, **kwargs):
        pass

    return wrapper
