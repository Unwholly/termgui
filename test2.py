import readchar as rc
import asyncio
from threading import Thread
from pyee.base import EventEmitter

ee = EventEmitter()

# print(rc.readkey())

# @ee.on('press')
# def on_press(key):
#     print(key)

# async def gk():
#     return await asyncio.to_thread(rc.readkey)


# async def main():
#     print(gk, 1)
#     print(gk, 2)

# print(asyncio.run(gk()))

@ee.on('press')
def on_press(key):
    print(key)

# print(rc.readkey())

print(7)

def lis():
    while True:
        key = rc.readkey()

        ee.emit('press', key)

t = Thread(target=lis)
t.start()
print(8)
print(rc.key.)