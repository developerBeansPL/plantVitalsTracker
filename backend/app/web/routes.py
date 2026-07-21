# Handlery route'ów dla blueprintu webowego: logowanie, wylogowanie oraz
# dashboard pokazujący zalogowanemu userowi parametry jego roślin
# (czerpiąc z tych samych modeli, do których zapisuje blueprint API).

from flask import render_template

from app.web import bp


@bp.route("/")
def dashboard():
    """TODO: sprawdź, czy użytkownik jest zalogowany (przekieruj do
    /login jeśli nie), pobierz jego rośliny z bazy i przekaż je do
    render_template("dashboard.html", ...)."""
    pass


@bp.route("/login", methods=["GET", "POST"])
def login():
    """TODO: przy GET - wyrenderuj login.html z formularzem.
    Przy POST - zweryfikuj dane logowania (patrz User.password_hash),
    zaloguj użytkownika (Flask-Login) i przekieruj na dashboard."""
    pass


@bp.route("/logout")
def logout():
    """TODO: wyloguj użytkownika (Flask-Login) i przekieruj na /login."""
    pass
