#!/usr/bin/env python3
#
# dump_measurements.py
#
# BOSO Measurement Dumper
#
# Version 3.0.0
#

import os
import sys
import asyncio

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from boso_ble import BosoBLE


def notification(sender, data):

    print()
    print("=" * 60)
    print("Notification")
    print("=" * 60)

    print("Sender :", sender)
    print("Bytes  :", len(data))
    print("HEX    :", data.hex(" "))
    print("RAW    :", list(data))

    if len(data) == 11:

        flags = data[0]

        sys = data[1] | (data[2] << 8)
        dia = data[3] | (data[4] << 8)
        map = data[5] | (data[6] << 8)
        pulse = data[7] | (data[8] << 8)

        print()
        print("Dekodiert")
        print("---------")
        print(f"Flags : {flags}")
        print(f"SYS   : {sys}")
        print(f"DIA   : {dia}")
        print(f"MAP   : {map}")
        print(f"PUL   : {pulse}")

        if sys == 2047:
            print()
            print("== ungültiger Datensatz ==")

    print("=" * 60)


async def main():

    ble = BosoBLE()

    while True:

        print()
        print("Scanne nach BOSO ...")

        device = await ble.scan(timeout=5)

        if device is None:

            print("Kein BOSO gefunden.")
            await asyncio.sleep(1)
            continue

        print()
        print("BOSO gefunden")
        print("----------------------------")
        print("Name   :", device.name)
        print("Adresse:", device.address)
        print()

        try:

            print("Verbinde ...")

            await ble.connect()

            print("Verbunden.")

            await ble.enable_measurements(notification)

            print("Blood Pressure Notification aktiviert.")
            print()
            print(">>> Jetzt Messung am BOSO starten <<<")
            print()

            while ble.client.is_connected:

                await asyncio.sleep(1)

        except KeyboardInterrupt:

            break

        except Exception as e:

            print()
            print("FEHLER:", e)

        finally:

            try:
                await ble.disable_measurements()
            except Exception:
                pass

            await ble.disconnect()

            print()
            print("Verbindung beendet.")
            print()
            print("Zurück zum Scannen ...")


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:

        print()
        print("Programm beendet.")

