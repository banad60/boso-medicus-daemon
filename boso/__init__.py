#
# __init__.py
#
# BOSO medicus Bluetooth Library
#
# Version 0.2.0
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

__version__ = "0.2.0"

from .protocol import (
    SERVICE_UUID,
    COMMAND_UUID,
)

from .client import BosoClient

__all__ = [
    "SERVICE_UUID",
    "COMMAND_UUID",
    "BosoClient",
]