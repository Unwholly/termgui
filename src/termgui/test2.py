import readchar as rc
import asyncio
from threading import Thread
from pyee.base import EventEmitter

ee = EventEmitter()

@ee.on('press')
def on_press(key):
    print(key)

def lis():
    while True:
        key = rc.readkey()

        ee.emit('press', key)

t = Thread(target=lis)
t.start()