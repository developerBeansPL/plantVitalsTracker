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

**Wersja 0**
| # | Pole        | Rozmiar (bity)             | Pozycja bitów | Jednostka / zakres | Wartość błędna (error) |
|---|-------------|------------------|-----------------|---------------------|-------|
| 1 | version | 5 | 27 - 31 | 0 (Protocol version) | N/A |
| 2 | irrigation  | 12 |  15 - 26   | 0 - 4096         |  4095     |
| 3 | humidity    | 7     |  8 - 14   | 0 - 100 (%)         |  127     |
| 4 | temperature | 7     | 1 - 7    | 1 - 126 (Offset: -63 °C)         |  0     |
| 5 | battery (low)  | 1     | 0    | 0 - 1 (1 = below 25%)         |  N/A     |


**Używamy kolejności big-endian**

Do ustalenia i zapisania tutaj również:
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
