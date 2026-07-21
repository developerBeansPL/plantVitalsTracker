# Dekoduje surowe bajty wysyłane przez firmware na VitalsReading.
#
# WAŻNE: firmware NIE wysyła JSON-a. Żeby oszczędzać pasmo i energię,
# wysyła ręcznie spakowaną tablicę liczb całkowitych jako surowe bajty
# w body żądania HTTP. Dokładny układ bajtów (ile intów, jakiego rozmiaru
# każdy z nich, w jakiej kolejności i w jakiej jednostce) jest opisany w
# docs/data-format.md - ten plik jest jedynym źródłem prawdy, które musi
# być spójne zarówno dla zespołu firmware, jak i backendu. Jeśli zmieniasz
# układ po jednej stronie, zaktualizuj docs/data-format.md ORAZ kod po
# obu stronach w tej samej zmianie.
#
# Wbudowany moduł Pythona `struct` to standardowe narzędzie do tego celu:
# zamienia surowe bajty na inty Pythona (i odwrotnie) według stringa
# formatu, np. struct.unpack(">4i", payload) czyta 4 inty big-endian
# po 4 bajty każdy.

import struct


def decode_reading(payload: bytes) -> dict:
    """Rozpakowuje surowe bajty czujników na słownik z odczytami.

    TODO:
    - gdy układ bajtów w docs/data-format.md zostanie ustalony, użyj
      struct.unpack(fmt, payload), gdzie `fmt` odpowiada temu układowi
    - zwróć słownik:
      {"irrigation": ..., "humidity": ..., "temperature": ..., "insolation": ...}
    """
    pass
