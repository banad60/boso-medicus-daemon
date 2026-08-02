#!/usr/bin/env python3
#
# storage.py
#
# BOSO Messwertspeicherung
#
# Version: 1.2.0
#

from pathlib import Path
import csv
import config


VERSION = "1.2.0"


def ensure_storage():
    """
    Legt das Datenverzeichnis und die CSV-Datei an.
    """

    csv_path = Path(config.CSV_FILE)
    csv_dir = csv_path.parent

    csv_dir.mkdir(parents=True, exist_ok=True)

    if not csv_path.exists():

        with open(csv_path, "w", newline="", encoding="utf-8") as f:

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

    csv_path = Path(config.CSV_FILE)

    with open(csv_path, "a", newline="", encoding="utf-8") as f:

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
