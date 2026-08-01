#!/usr/bin/env python3

import asyncio

from boso.client import BosoClient


ADDRESS = "3C:E4:B0:A3:EB:41"


async def main():

    cli = BosoClient(ADDRESS)

    print("Verbinde...")

    await cli.connect()

    print("Verbunden.")

    await asyncio.sleep(10)

    await cli.disconnect()

    print("Getrennt.")


try:
    asyncio.run(main())

except KeyboardInterrupt:
    print("\nAbbruch.")