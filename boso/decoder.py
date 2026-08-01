#!/usr/bin/env python3
#
# decoder.py
#
# BOSO Blood Pressure Decoder
#
# Version 2.0.0
#

INVALID = 0x07FF


def decode(data):
    """
    Dekodiert einen BOSO-Measurement-Datensatz.

    Rückgabe:
        None             -> ungültiger Datensatz
        dict             -> gültige Messung
    """

    if len(data) < 9:
        return None

    flags = data[0]

    sys = data[1] | (data[2] << 8)
    dia = data[3] | (data[4] << 8)
    mapv = data[5] | (data[6] << 8)
    pulse = data[7] | (data[8] << 8)

    if (
        sys == INVALID or
        dia == INVALID or
        mapv == INVALID or
        pulse == INVALID
    ):
        return None

    return {
        "flags": flags,
        "sys": sys,
        "dia": dia,
        "map": mapv,
        "pulse": pulse,
    }


def print_measurement(data):
    """
    Gibt eine dekodierte Messung formatiert aus.
    """

    m = decode(data)

    if m is None:
        print("Ungültiger Datensatz")
        return

    print(
        f"{m['sys']:3d}/{m['dia']:3d} mmHg   "
        f"MAP={m['map']:3d}   "
        f"Puls={m['pulse']:3d}"
    )

