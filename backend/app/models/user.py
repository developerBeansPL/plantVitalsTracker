# Zarejestrowana osoba, która może zalogować się do dashboardu webowego.
# User jest właścicielem jednego lub więcej Trackerów (urządzeń), a przez
# nie - Plantów (roślin).
#
# Hasła: nigdy nie zapisuj hasła jawnym tekstem w kolumnie `password`.
# Zapisuj hash (np. przez werkzeug.security.generate_password_hash) w
# kolumnie nazwanej np. `password_hash` i porównuj hashe przy logowaniu.
#
# UserMixin (Flask-Login) dokleja do modelu metody/property, których
# Flask-Login wymaga od "zalogowywalnego" obiektu (is_authenticated,
# is_active, is_anonymous, get_id()), więc nie trzeba pisać ich ręcznie.
# user_loader to callback, którego Flask-Login używa, żeby na podstawie
# id zapisanego w sesji odtworzyć obiekt User przy każdym żądaniu.

from flask_login import UserMixin

from app.extensions import db, login_manager


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    trackers = db.relationship("Tracker", backref="owner", lazy=True)


@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    return db.session.get(User, int(user_id))
