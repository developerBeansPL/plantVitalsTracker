# Format danych firmware → backend

Mikrokontroler **nie** wysyła do backendu JSON-a. Wysyła małą, ręcznie
spakowaną tablicę liczb całkowitych jako surowe body żądania HTTP POST, żeby
payload (a więc zużycie energii/pasma) był jak najmniejszy.

Ten plik jest **jedynym źródłem prawdy** dla tego układu bajtów. Zarówno kod
firmware (`firmware/`), jak i dekoder po stronie backendu
(`backend/app/api/parsing.py`) muszą się z nim dokładnie zgadzać. Jeśli
zmieniasz układ, zaktualizuj ten plik ORAZ kod po obu stronach w tej samej
zmianie - niezgodność w tym miejscu oznacza ciche uszkodzenie odczytów, a
nie błąd, który od razu zobaczysz.

## Układ payloadu (wersja robocza - do potwierdzenia)

Payload to płaska sekwencja liczb całkowitych o stałej szerokości, w stałej
kolejności, odpowiadająca odczytom z czujników w modelu `VitalsReading`
(`backend/app/models/reading.py`):

| # | Pole        | Typ              | Rozmiar (bajty) | Jednostka / zakres | Uwagi |
|---|-------------|------------------|-----------------|---------------------|-------|
| 1 | irrigation  | do ustalenia (np. int32) | do ustalenia    | do ustalenia         |       |
| 2 | humidity    | do ustalenia     | do ustalenia    | do ustalenia         |       |
| 3 | temperature | do ustalenia     | do ustalenia    | do ustalenia         |       |
| 4 | insolation  | do ustalenia     | do ustalenia    | do ustalenia         |       |

Do ustalenia i zapisania tutaj również:
- **Kolejność bajtów (endianness)**: np. big-endian vs little-endian - musi
  być taka sama po obu stronach (moduł `struct` w Pythonie i kod pakujący
  na mikrokontrolerze muszą użyć tego samego wyboru).
- **Ze znakiem czy bez znaku** dla każdego pola.
- **Ewentualne bajty nagłówka/wersjonowania** przed wartościami z czujników
  (żeby format dało się zmienić w przyszłości bez cichego psucia
  starego firmware).
- **Jak urządzenie się uwierzytelnia** przy żądaniu obok tego binarnego body
  (np. nagłówek z kluczem API) - patrz `backend/app/api/auth.py`.

## Dekodowanie po stronie backendu

`backend/app/api/parsing.py` to jedyne miejsce, w którym ten układ jest
dekodowany, przy użyciu wbudowanego modułu Pythona `struct` (np.
`struct.unpack(fmt, payload)`, gdzie `fmt` koduje kolejność bajtów i
rozmiary pól z tabeli powyżej).
