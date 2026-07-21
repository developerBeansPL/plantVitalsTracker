# Modele bazy danych (tabele) mieszkają w tym folderze, jeden plik na tabelę.
#
# Importujemy je wszystkie tutaj, żeby `from app.models import User`
# działało z każdego miejsca w kodzie, oraz żeby Flask-Migrate "widział"
# każdy model przy skanowaniu zmian schematu do wygenerowania migracji.

from app.models.user import User
from app.models.tracker import Tracker
from app.models.plant import Plant
from app.models.reading import VitalsReading

__all__ = ["User", "Tracker", "Plant", "VitalsReading"]
