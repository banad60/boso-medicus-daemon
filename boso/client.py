#!/usr/bin/env python3
#
# Version 0.1.1
#
from bleak import BleakClient

from .protocol import BOSO_CHAR


class BosoClient:

    def __init__(self, address):
        self.address = address
        self.client = BleakClient(address)

    async def connect(self):
        await self.client.connect()

    async def disconnect(self):
        if self.client.is_connected:
            await self.client.disconnect()

    async def read(self, uuid):
        return await self.client.read_gatt_char(uuid)

    async def write(self, uuid, data):
        await self.client.write_gatt_char(uuid, data)

    async def start_notify(self, uuid, callback):
        await self.client.start_notify(uuid, callback)

    async def stop_notify(self, uuid):
        await self.client.stop_notify(uuid)

    async def send(self, data):
        await self.write(BOSO_CHAR, data)