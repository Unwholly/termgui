from cli import CLI
import time
import struct
from datetime import datetime, timezone

hs = []

NAMEMIN = 1
NAMEMAX = 16

messageid = 0

username = 'Jan'

if False:
    username = input('Enter nickname > ')

    while len(username.encode()) < NAMEMIN or len(username.encode()) > NAMEMAX:
        print(f'username must be between {NAMEMIN} and {NAMEMAX} bytes!')

cli = CLI(username)
cli.startlistener()

try:
    while not cli.shouldstop():
        if cli.getsend():
            msg = cli.getmsg()
            cli.sent()
            if msg in cli.acmds:
                if msg in cli.cmds['exit']:
                    raise KeyboardInterrupt()
                elif msg in cli.cmds['help']:
                    print(':p')
            else:
                messageid += 1
                
except KeyboardInterrupt:
    raise

cli.stop()