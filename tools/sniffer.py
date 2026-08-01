#!/usr/bin/env python3

import asyncio

from bleak import BleakScanner

SCAN_TIME = 5


async def main():

    while True:

        print("\nScanne...\n")

        devices = await BleakScanner.discover(timeout=SCAN_TIME)

        found = False

        for dev in devices:

            name = dev.name or ""

            if "boso" in name.lower():

                found = True

                print("========================================")
                print("Name :", dev.name)
                print("MAC  :", dev.address)
                print("RSSI :", dev.rssi)
                print("========================================")

        if not found:
            print("Kein BOSO gefunden.")


try:
    asyncio.run(main())

except KeyboardInterrupt:
    print("\nBeendet.")