bosod
=====

Linux daemon for automatic download of measurements from
boso medicus Bluetooth blood pressure monitors.

Status
------
Work in progress.

Features
--------
- automatic BLE scan
- automatic reconnect
- Blood Pressure Service (0x1810)
- CSV storage
- measurement decoder

Requirements
------------
Python 3.12+
bleak

Project layout
--------------
bosod.py         daemon
boso_ble.py      BLE communication
boso/            decoder, storage, protocol
tools/           helper tools
data/            generated measurements (ignored by git)
logs/            runtime logs (ignored)
archive/         old versions (ignored)

Tested on
---------
Ubuntu 24.04
Python 3.12
BlueZ

Start
-----
python3 bosod.py
