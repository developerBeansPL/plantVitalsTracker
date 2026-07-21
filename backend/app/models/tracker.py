# Tracker to jedno fizyczne urządzenie z mikrokontrolerem w terenie.
# Należy do jednego User-a i jest przypisany do jednej Plant (rośliny).
#
# api_key: sekret, który urządzenie wysyła przy każdym odczycie, żeby
# endpointy /api wiedziały, do którego trackera (a więc którego
# usera/rośliny) należą dane. Patrz app/api/auth.py.

from app.extensions import db


class Tracker(db.Model):
    __tablename__ = "trackers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    api_key = db.Column(db.String(64), unique=True, nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    plant_id = db.Column(db.Integer, db.ForeignKey("plants.id"), nullable=True)

    readings = db.relationship("VitalsReading", backref="tracker", lazy=True)
