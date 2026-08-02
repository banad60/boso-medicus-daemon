#
# __init__.py
#
# BOSO medicus Bluetooth Library
#
# Version 0.2.1
#

"""
BOSO Bluetooth Library

Dieses Paket enthält alle BOSO-spezifischen Komponenten:

    protocol.py   Bluetooth UUIDs und Protokollkonstanten
    client.py     Allgemeiner BLE-Client
    decoder.py    Dekodierung der BOSO-Messdaten

Die eigentliche Bluetooth-Kommunikation erfolgt über boso_ble.py
im Projektverzeichnis.

Der Daemon (bosod.py) verwendet ausschließlich die öffentliche
Schnittstelle dieses Pakets.
"""

__version__ = "0.2.1"

from .protocol import (
    BOSO_SERVICE,
    BOSO_CHAR,
    BP_SERVICE,
    BP_MEASURE,
)

from .client import BosoClient

__all__ = [
    "BOSO_SERVICE",
    "BOSO_CHAR",
    "BP_SERVICE",
    "BP_MEASURE",
    "BosoClient",
]

