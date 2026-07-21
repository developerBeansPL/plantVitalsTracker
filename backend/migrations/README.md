# migrations/

Ten folder jest na razie celowo pusty. Zostanie automatycznie wypełniony
przy pierwszym uruchomieniu `flask db init` (Flask-Migrate), a potem
za każdym razem, gdy `flask db migrate` wykryje zmianę w modelach, pojawi
się tu nowy, zwersjonowany plik. **Nie twórz plików w tym folderze ręcznie.**