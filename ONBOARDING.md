# Onboarding

Witaj - ten dokument tłumaczy, co jest w tym repozytorium i po co, aby się tu
odnaleźć. Następnie przeczytaj [`docs/architecture.md`](docs/architecture.md),
żeby zobaczyć, jak wszystko się łączy.

## Czym jest ten projekt

System do śledzenia kondycji roślin. Małe urządzenie ("tracker") jest wbite w glebę w doniczce 
rośliny, mierzy nawadnianie/wilgotność/temperaturę/nasłonecznienie i periodycznie
(konkretny odstęp czasowy jest do ustalenia)wysyła te dane do serwera. 
Użytkownicy mają wgląd w te dane na stronie internetowej, po zalogowaniu się na swoje 
konto (a docelowo także w aplikacji mobilnej).

## Trzy komponenty (foldery najwyższego poziomu)

- **`firmware/`** - kod, który działa na samym mikrokontrolerze.
- **`backend/`** - serwer webowy w Pythonie (Flask), który
  robi dwie rzeczy: odbiera dane z urządzeń oraz pokazuje te dane użytkownikom
  na stronie.
- **`mobile/`** - jeszcze nierozpoczęte. Docelowo aplikacja **Flutter** oferująca
  ten sam dashboard co `backend/`, ale jako aplikacja na telefon.

## Kluczowe technologie użyte w `backend/` i do czego służą

- **Flask** - framework webowy w Pythonie, który zamienia przychodzące
  żądania HTTP na wywołania funkcji Pythona.
- **Wzorzec app factory** (`create_app()` w `backend/app/__init__.py`) -
  zamiast jednego globalnego `app = Flask(...)`, budujemy aplikację wewnątrz
  funkcji. To bardzo popularny wzorzec we Flasku, gdy projekt rośnie poza
  jeden plik; ma znaczenie głównie przy testowaniu i konfiguracji. Wystarczy wiedzieć, że
  `create_app()` to miejsce, w którym łączone są route'y.
- **Blueprinty** (`backend/app/api/`, `backend/app/web/`) - sposób na
  grupowanie powiązanych route'ów w osobny mini-moduł zamiast jednego
  wielkiego pliku. Mamy dwa: `api` (rozmawia z nim firmware, a
  później aplikacja Flutter) oraz `web` (rozmawia z nim użytkownik przez
  przeglądarkę).
- **SQLAlchemy** (`backend/app/models/`) - pozwala opisywać tabele bazy
  danych jako klasy Pythona (patrz `models/user.py` itd.) zamiast pisać
  surowy SQL.
- **Flask-Migrate** (`backend/migrations/`) - śledzi zmiany w
  definicjach tabel SQL w czasie jako "migracje", dzięki czemu prawdziwa baza
  danych może być bezpiecznie aktualizowana zamiast tworzona od zera za
  każdym razem.
- **Szablony Jinja** (`backend/app/templates/`) - pliki HTML z placeholderami
  `{{ ... }}`, które Flask wypełnia prawdziwymi danymi, zanim wyśle stronę
  do przeglądarki.
- **SQLite vs PostgreSQL** - SQLite (baza danych, która jest po prostu
  jednym plikiem na dysku, `backend/instance/*.db`) używamy lokalnie do
  developmentu, bo nie wymaga żadnej konfiguracji. PostgreSQL to "prawdziwy"
  serwer bazodanowy, na który przejdziemy później w produkcji. Kod się nie
  zmienia przy tej zmianie - zmienia się tylko ustawienie `DATABASE_URL` w `.env`.

## Jedna rzecz, którą trzeba zrobić dobrze: format danych z firmware

W przeciwieństwie do typowego API webowego, firmware **nie** wysyła JSON-a -
wysyła skompresowaną, spakowaną tablicę surowych liczb całkowitych, żeby
oszczędzać energię/pasmo na urządzeniu. Ten format bajt-po-bajcie jest
opisany raz, w [`docs/data-format.md`](docs/data-format.md), i zarówno kod
firmware, jak i `backend/app/api/parsing.py` muszą się z nim dokładnie
zgadzać. Przeczytaj ten plik, zanim zaczniesz dotykać kodu wysyłania danych
po którejkolwiek stronie.

## Od czego zacząć czytanie kodu

1. [`docs/architecture.md`](docs/architecture.md) - ogólny obraz całości.
2. `backend/app/__init__.py` - jak jest złożona aplikacja Flask.
3. `backend/app/models/` - jakie dane przechowujemy.
4. `backend/app/api/` i `backend/app/web/` - właściwe endpointy/strony.

Każdy plik w `backend/` zaczyna się od komentarza wyjaśniającego, do czego
służy - przeczytaj te komentarze, zanim zaczniesz pisać nowy kod w danym
pliku.

Powodzenia! ;3