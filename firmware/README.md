# firmware/

Kod działający na samym mikrokontrolerze (fizyczne urządzenie podpięte do
rośliny). Odczytuje czujniki (nawadnianie, wilgotność, temperatura,
nasłonecznienie) i cyklicznie (domyślnie: co 30 minut) wysyła odczyt
POST-em do endpointu backendu `/api/v1/readings`.

## Wysyłanie danych do backendu

Firmware **nie** wysyła JSON-a. Żeby payloady były małe i oszczędzać
baterię/pasmo, wysyła ręcznie spakowaną binarną tablicę liczb całkowitych
bezpośrednio w body żądania POST. Dokładny układ bajtów (kolejność pól,
rozmiar intów, endianness, jednostki) to wspólny kontrakt między firmware
a backendem - jest opisany w
[`../docs/data-format.md`](../docs/data-format.md), a nie tutaj, żeby obie
strony zawsze czytały tę samą definicję. Jeśli zmieniasz układ payloadu,
zaktualizuj ten plik i kod po obu stronach razem.