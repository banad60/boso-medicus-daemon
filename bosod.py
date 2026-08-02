#!/usr/bin/env python3
#
# bosod.py
#
# BOSO Daemon
#
# Version: 0.6.4
#
import config

import asyncio
from datetime import datetime

from boso_ble import BosoBLE
from boso.decoder import decode
from boso.storage import (
    ensure_storage,
    save_measurement,
)
from boso.logger import log


VERSION = "0.6.4"

ble = BosoBLE()


# ---------------------------------------------------------
# Notification Callback
# ---------------------------------------------------------

async def notification(sender, data):

    log(4, "[RX]", data.hex(" "))

    try:

        m = decode(data)

        #
        # unbekanntes Paket
        #

        if m is None:

            log(3, "[DECODER] unbekanntes Paket")
            return

        #
        # Dummy-Datensatz ignorieren
        #

        if m["sys"] == config.DUMMY_MEASUREMENT_THRESHOLD:

            log(4, "[DECODER] Dummy-Datensatz")
            return

        #
        # ergänzen
        #

        m["timestamp"] = datetime.now().isoformat(timespec="seconds")

        if ble.device:
            m["device"] = ble.device.name.strip()
        else:
            m["device"] = config.DEVICE_NAME

        m["user"] = 0

        #
        # speichern
        #

        save_measurement(m)

        #
        # Ausgabe
        #

        print()
        print("=" * 60)
        print(m["timestamp"])
        print()
        print("Gerät :", m["device"])
        print()
        print(f"SYS : {m['sys']:3d} mmHg")
        print(f"DIA : {m['dia']:3d} mmHg")
        print(f"MAP : {m['map']:3d} mmHg")
        print(f"PUL : {m['pulse']:3d} /min")
        print()
        print("Messung gespeichert.")
        print("=" * 60)
        print()

    except Exception as e:

        log(1, "[NOTIFY]", repr(e))


# ---------------------------------------------------------
# Hauptprogramm
# ---------------------------------------------------------

async def main():

    print()
    print("bosod", VERSION)
    print()

    ensure_storage()

    while True:

        try:

            #
            # SCAN
            #

            log(2, "[STATE] SCAN")

            print("Suche BOSO ...")

            dev = await ble.scan(config.SCAN_TIMEOUT)

            if dev is None:

                print("kein Gerät")
                # await asyncio.sleep(2)
                await asyncio.sleep(config.SCAN_TIMEOUT)
                continue

            print()
            print("BOSO gefunden")
            print(dev.name)
            print(dev.address)
            print()

            #
            # CONNECT
            #

            log(2, "[STATE] CONNECT")

            # print("Verbinde ...")
            log(2, "Verbinde ...")

            await ble.connect()

            # print("Verbunden.")
            # print()
            log(2, "Verbunden")

            #
            # NOTIFY
            #

            log(2, "[STATE] START_NOTIFY")

            ok = await ble.enable_measurements(notification)

            if not ok:

                log(1, "Notifications konnten nicht aktiviert werden.")
                continue

            # print("Warte auf Messungen ...")
            # print()
            log(2, "Warte auf Messungen ...")

            #
            # WAIT
            #

            log(2, "[STATE] WAIT")

            while ble.client and ble.client.is_connected:

                await asyncio.sleep(1)

            log(2, "[STATE] REMOTE_DISCONNECT")

        except KeyboardInterrupt:

            raise

        except Exception as e:

            log(1, "[MAIN]", repr(e))

        finally:

            #
            # DISCONNECT
            #

            if ble.connected:

                log(2, "[STATE] DISCONNECT")

                disconnected = await ble.disconnect()

                if disconnected:

                    # print("Getrennt.")
                    # print()
                    log(2, "Getrennt. ...")


            await asyncio.sleep(config.RECONNECT_DELAY)

# ---------------------------------------------------------

if __name__ == "__main__":

    try:

        asyncio.run(main())

    except KeyboardInterrupt:

        print()
        print("Daemon beendet.")
