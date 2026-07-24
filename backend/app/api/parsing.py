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
    """Unpacks raw bytes from the firmware into a dictionary of vital readings."""

    if len(payload) != 4:
        raise ValueError(f"Oczekiwano 4 bajtów, otrzymano {len(payload)}")

    (data_int,) = struct.unpack(">I", payload)

    version_raw = (data_int >> 27) & 0x1F

    if version_raw == 0:
        return _decode_version_0(data_int, version_raw)
    
    
    else:
        raise ValueError(f"Nieobsługiwana wersja payloadu: {version_raw}")

def _decode_version_0(data_int: int, version_raw: int) -> dict:
    """Decodes the payload in version 0 according to the specification (32 bits)."""
    
    # Reading data from 32 bits
    battery_raw = data_int & 0x1
    air_temp_raw = (data_int >> 1) & 0x7F
    humidity_raw = (data_int >> 8) & 0x7F
    soil_moisture_raw = (data_int >> 15) & 0xFFF

    # Checking for special values that indicate "no data"
    irrigation = None if soil_moisture_raw == 4095 else soil_moisture_raw
    humidity = None if humidity_raw == 127 else humidity_raw
    temperature = air_temp_raw - 63
    if temperature == -63:
        temperature = None
        
    battery_low = bool(battery_raw)

    return {
        "irrigation": irrigation,
        "humidity": humidity,
        "temperature": temperature,
        "battery": battery_low,
    }
