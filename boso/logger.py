DEBUG = 4

def set_debug(level):
    global DEBUG
    DEBUG = level

def log(level, *msg):

    if level <= DEBUG:
        print(*msg)
