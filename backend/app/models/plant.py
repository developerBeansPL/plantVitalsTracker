# Plant to prawdziwa roślina, która jest monitorowana - urządzenie Tracker
# jest fizycznie umieszczone w glebie i raportuje jej parametry.

from app.extensions import db


class Plant(db.Model):
    __tablename__ = "plants"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    species = db.Column(db.String(255), nullable=True)

    trackers = db.relationship("Tracker", backref="plant", lazy=True)
