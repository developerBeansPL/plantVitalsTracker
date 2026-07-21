# Jeden VitalsReading = jeden zrzut danych wysłany przez Tracker (mniej
# więcej co 30 minut). Cztery pola z czujnikami poniżej odpowiadają czterem
# wartościom spakowanym w binarnym payloadzie firmware - patrz
# docs/data-format.md oraz app/api/parsing.py, który dekoduje ten payload
# na VitalsReading.

import datetime

from app.extensions import db


class VitalsReading(db.Model):
    __tablename__ = "vitals_readings"

    id = db.Column(db.Integer, primary_key=True)
    recorded_at = db.Column(
        db.DateTime,
        default=lambda: datetime.datetime.now(datetime.UTC),
        nullable=False,
    )

    irrigation = db.Column(db.Integer, nullable=False)
    humidity = db.Column(db.Integer, nullable=False)
    temperature = db.Column(db.Integer, nullable=False)
    insolation = db.Column(db.Integer, nullable=False)

    tracker_id = db.Column(db.Integer, db.ForeignKey("trackers.id"), nullable=False)

    # Dashboard i API będą najczęściej pytać o "najnowsze odczyty danego
    # trackera" (WHERE tracker_id = ... ORDER BY recorded_at DESC) - ten
    # złożony indeks przyspiesza właśnie takie zapytanie. FK samo w sobie
    # nie tworzy indeksu automatycznie.
    __table_args__ = (
        db.Index("ix_vitals_readings_tracker_id_recorded_at", "tracker_id", "recorded_at"),
    )
