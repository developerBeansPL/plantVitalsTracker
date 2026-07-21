# Blueprint API: endpointy konsumowane przez maszyny, nie przez ludzi.
#   - Firmware mikrokontrolera wysyła tu odczyty czujników przez POST.
#   - Przyszła aplikacja mobilna Flutter będzie tu robić GET po dane
#     roślin/trackerów.
#
# Ten blueprint jest podpięty pod /api/v1 (patrz app/__init__.py), więc
# route zdefiniowany jako "/readings" w routes.py jest dostępny pod
# POST /api/v1/readings.

from flask import Blueprint

bp = Blueprint("api", __name__)

from app.api import routes  # noqa: E402,F401  (import na dole, żeby uniknąć importu cyklicznego)
