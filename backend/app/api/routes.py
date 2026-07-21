# Handlery route'ów dla blueprintu API. Mieszkają tu dwa rodzaje endpointów:
#
#   - Endpoint(y) przyjmujące dane, które wywołuje firmware, np.
#     POST /readings. Czytają surowe bajty z body żądania
#     (request.get_data()), a NIE request.get_json() - patrz
#     app/api/parsing.py po wyjaśnienie dlaczego.
#
#   - Endpointy zwracające dane dla ludzi/aplikacji, np. GET /plants,
#     GET /trackers. Zachowują się jak zwykłe API JSON.

from app.api import bp
from app.api.auth import require_device_api_key, require_user_token
from app.api.parsing import decode_reading


@bp.route("/readings", methods=["POST"])
@require_device_api_key
def post_reading():
    """TODO: odczytaj surowe bajty (request.get_data()), zdekoduj je
    (decode_reading), zapisz jako nowy VitalsReading przypisany do
    trackera z uwierzytelnienia, zwróć 201."""
    pass


@bp.route("/plants", methods=["GET"])
@require_user_token
def list_plants():
    """TODO: zwróć listę roślin zalogowanego użytkownika jako JSON."""
    pass


@bp.route("/trackers", methods=["GET"])
@require_user_token
def list_trackers():
    """TODO: zwróć listę trackerów zalogowanego użytkownika jako JSON."""
    pass
