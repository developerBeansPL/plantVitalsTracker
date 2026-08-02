# Handlery route'ów dla blueprintu API. Mieszkają tu dwa rodzaje endpointów:
#
#   - Endpoint(y) przyjmujące dane, które wywołuje firmware, np.
#     POST /readings. Czytają surowe bajty z body żądania
#     (request.get_data()), a NIE request.get_json() - patrz
#     app/api/parsing.py po wyjaśnienie dlaczego.
#
#   - Endpointy zwracające dane dla ludzi/aplikacji, np. GET /plants,
#     GET /trackers. Zachowują się jak zwykłe API JSON.

from flask import request, jsonify, g
from app.api import bp
from app.api.auth import require_device_api_key, require_user_token
from app.api.parsing import decode_reading
from app.extensions import db
from app.models import VitalsReading


@bp.route("/readings", methods=["POST"])
@require_device_api_key
def post_reading():
    """Firmware endpoint for submitting vital readings."""
    raw_data = request.get_data();

    if not raw_data:
        return jsonify({"error": "No data provided"}), 400

    # checking for exception in decode_reading function and returning error message if any
    try:
        decoded_data = decode_reading(raw_data)
    except Exception as e:
        return jsonify({"error": f"Parse error: {str(e)}"}), 400

    # saving the decoded data to the database
    new_reading = VitalsReading(
        tracker_id=g.tracker.id,
        irrigation=decoded_data["irrigation"],
        humidity=decoded_data["humidity"],
        temperature=decoded_data["temperature"],
        battery=decoded_data["battery"]
    )
    db.session.add(new_reading)
    db.session.commit()

    return jsonify({"message": "Reading saved successfully"}), 201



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
