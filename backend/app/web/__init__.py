# Blueprint webowy: strony HTML renderowane dla człowieka korzystającego
# z przeglądarki (strona logowania, dashboard pokazujący parametry roślin
# itd). Korzysta z szablonów w app/templates/ i zasobów w app/static/.
#
# Podpięty pod ścieżkę główną (patrz app/__init__.py), więc "/dashboard"
# zdefiniowany w routes.py jest dostępny pod GET /dashboard.

from flask import Blueprint

bp = Blueprint("web", __name__)

from app.web import routes  # noqa: E402,F401  (import na dole, żeby uniknąć importu cyklicznego)
