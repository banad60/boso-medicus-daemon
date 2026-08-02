#!/usr/bin/env python3
#
# boso_ble.py
#
# BOSO medicus Bluetooth LE Funktionen
#
# Version: 0.4.4
#
import config

import asyncio

from bleak import BleakClient
from bleak import BleakScanner

from boso.logger import log

from boso.protocol import BOSO_SERVICE, BOSO_CHAR, BP_SERVICE, BP_MEASURE

class BosoBLE:

    # UUIDs aus protocol.py importiert

    async def enable_measurements(self, callback):
        await self.client.start_notify(
            BP_MEASURE,  # direkt nutzen
            callback
        )

    # ---------------------------------------------------------

    def __init__(self):

        self.device = None
        self.client = None
        self.connected = False

    # ---------------------------------------------------------

    def _disconnected(self, client):

        log(2, "[BLE] disconnected callback")

        self.connected = False

    # ---------------------------------------------------------

    @staticmethod
    def hexdump(data):

        if data is None:
            return "<None>"

        if len(data) == 0:
            return "<leer>"

        return data.hex(" ")

    # ---------------------------------------------------------

    async def scan(self, timeout=config.SCAN_TIMEOUT):

        log(3, "[BLE] scan()")

        devices = await BleakScanner.discover(timeout=timeout)

        log(4, f"[BLE] {len(devices)} Geräte gefunden")

        for d in devices:

            name = d.name or ""

            log(4, f"[BLE] {name} {d.address}")

            if config.DEVICE_SEARCH_NAME.lower() in name.lower():

                self.device = d

                log(2, "[BLE] BOSO gefunden")

                return d

        return None

    # ---------------------------------------------------------

    async def connect(self):

        if self.device is None:
            raise RuntimeError("Kein BOSO-Gerät ausgewählt.")

        log(2, "[BLE] connect()")

        self.client = BleakClient(
            self.device,
            disconnected_callback=self._disconnected
        )

        await self.client.connect()

        if not self.client.is_connected:
            raise RuntimeError("Verbindung fehlgeschlagen.")

        self.connected = True

        log(2, "[BLE] verbunden")

        #
        # MTU
        #

        mtu = getattr(self.client, "mtu_size", "?")

        log(3, f"[BLE] MTU: {mtu}")

        #
        # Services komplett ausgeben
        #

        log(3, "[BLE] Services")

        for service in self.client.services:

            log(3, f"  SERVICE {service.uuid}")

            for char in service.characteristics:

                props = ",".join(char.properties)

                log(
                    3,
                    f"    CHAR {char.uuid} ({props})"
                )

                #
                # Descriptoren
                #

                for desc in char.descriptors:

                    log(
                        3,
                        f"      DESC {desc.uuid}"
                    )

                    try:

                        value = await self.client.read_gatt_descriptor(
                            desc.handle
                        )

                        log(
                            3,
                            "           =",
                            self.hexdump(value)
                        )

                    except Exception as e:

                        log(
                            4,
                            "           read failed:",
                            repr(e)
                        )

    # ---------------------------------------------------------

    async def disconnect(self):

        if self.client is None:
            return False

        had_connection = self.connected

        log(2, "[BLE] disconnect()")

        try:

            if self.client.is_connected:

                try:
                    await self.disable_measurements()
                except Exception:
                    pass

                try:
                    await self.disable_vendor_notifications()
                except Exception:
                    pass

                await self.client.disconnect()

        except Exception as e:

            log(
                2,
                "[BLE] disconnect:",
                repr(e)
            )

        self.connected = False
        self.client = None
        self.device = None

        return had_connection

    # ---------------------------------------------------------

    async def read(self, uuid):

        value = await self.client.read_gatt_char(uuid)

        log(
            4,
            "[BLE] READ",
            uuid,
            "=",
            self.hexdump(value)
        )

        return value

    # ---------------------------------------------------------

    async def write(self, uuid, data):

        log(
            4,
            "[BLE] WRITE",
            uuid,
            "=",
            self.hexdump(data)
        )

        await self.client.write_gatt_char(uuid, data)

    # ---------------------------------------------------------

    async def enable_measurements(self, callback):

        log(2, "[BLE] enable_measurements()")

        for attempt in range(config.NOTIFY_RETRY_ATTEMPTS):

            try:

                await self.client.start_notify(
                    BP_MEASURE,
                    callback
                )

                log(
                    2,
                    "[BLE] Notifications aktiviert"
                )

                return True

            except Exception as e:

                log(
                    2,
                    f"[BLE] Notify Versuch {attempt+1}: {repr(e)}"
                )

                await asyncio.sleep(config.NOTIFY_RETRY_DELAY)

        return False

    # ---------------------------------------------------------

    async def disable_measurements(self):

        if self.client is None:
            return

        try:

            await self.client.stop_notify(
                BP_MEASURE
            )

            log(
                2,
                "[BLE] Notifications deaktiviert"
            )

        except Exception as e:

            log(
                3,
                "[BLE] stop_notify:",
                repr(e)
            )

    # ---------------------------------------------------------

    async def enable_vendor_notifications(self, callback):

        log(
            2,
            "[BLE] enable_vendor_notifications()"
        )

        await self.client.start_notify(
            BOSO_CHAR,
            callback
        )

    # ---------------------------------------------------------

    async def disable_vendor_notifications(self):

        if self.client is None:
            return

        try:

            await self.client.stop_notify(
                BOSO_CHAR
            )

        except Exception as e:

            log(
                3,
                "[BLE] stop vendor:",
                repr(e)
            )
