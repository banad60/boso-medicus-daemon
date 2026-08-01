#!/usr/bin/env python3

import asyncio

from bleak import BleakClient


ADDRESS = "3C:E4:B0:A3:EB:41"

UUIDS = [
    "00002a29-0000-1000-8000-00805f9b34fb",
    "00002a24-0000-1000-8000-00805f9b34fb",
    "00002a25-0000-1000-8000-00805f9b34fb",
    "00002a26-0000-1000-8000-00805f9b34fb",
    "00002a27-0000-1000-8000-00805f9b34fb",
    "00002a28-0000-1000-8000-00805f9b34fb",
    "00002a2a-0000-1000-8000-00805f9b34fb",
]


async def main():

    async with BleakClient(ADDRESS) as client:

        for uuid in UUIDS:

            try:

                data = await client.read_gatt_char(uuid)

                try:
                    txt = data.decode().strip()
                except Exception:
                    txt = data.hex()

                print(uuid)
                print("   ", txt)

            except Exception as e:
                print(uuid)
                print("   Fehler:", e)


asyncio.run(main())