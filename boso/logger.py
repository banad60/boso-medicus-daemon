#
# logger.py
#

import config

def log(level, *args):
    if config.DEBUG >= level:
        print(*args)

def error(*args):
    log(0, "[ERR]", *args)

def info(*args):
    log(1, *args)

def ble(*args):
    log(2, "[BLE]", *args)

def state(*args):
    log(2, "[STATE]", *args)

def rx(*args):
    log(3, "[RX]", *args)

def hexdump(data):
    if config.DEBUG >= 4:
        print("[HEX]", " ".join(f"{b:02x}" for b in data))