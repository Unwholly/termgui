from threading import Thread, Event
import random, time

def r(c):
    print(c)

def startpolling(intervalms: int, reciever):
    def poller():
        lastupdate = time.time()
        while True:
            if  time.time() - lastupdate > intervalms/1000:
                lastupdate = time.time()
                r(random.randint(0,110000))
    
    thread = Thread(target=poller)
    thread.start()

startpolling(500, r)