from threading import Thread, Event
import random

def r(c):
    print(c)

def startpolling(intervalms: int, reciever):
    def poller():
        while not event.wait(intervalms/1000):
            reciever(random.randint(0,10000))
    
    event = Event()
    thread = Thread(target=poller)
    thread.start()

startpolling(500, r)