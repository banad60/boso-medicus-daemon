#!/usr/bin/env python3
#
# storage.py
#
# BOSO Messwertspeicherung
#
# Version: 1.1.0
#

from pathlib import Path
import csv


VERSION = "1.1.0"


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CSV_FILE = DATA_DIR / "measurements.csv"


def ensure_storage():
    """
    Legt das Datenverzeichnis und die CSV-Datei an.
    """

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not CSV_FILE.exists():

        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:

            writer = csv.writer(f)

            writer.writerow([
                "timestamp",
                "device",
                "user",
                "sys",
                "dia",
                "map",
                "pulse"
            ])

def save_measurement(m):
    """
    Speichert eine Messung.

    Erwartet:

        {
            "timestamp": "...",
            "device": ...,
            "user": ...,
            "sys": ...,
            "dia": ...,
            "map": ...,
            "pulse": ...
        }
    """

    ensure_storage()

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        writer.writerow([
            m["timestamp"],
            m["device"],
            m["user"],
            m["sys"],
            m["dia"],
            m["map"],
            m["pulse"]
        ])

