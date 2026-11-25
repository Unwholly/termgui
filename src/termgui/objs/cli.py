import shutil
import readchar as rc
from threading import Thread
from pyee.base import EventEmitter

class CLI:
    instance = None

    EVENT_KEYPRESS = 'keypress'

    def __init__(self) -> None:
        s = shutil.get_terminal_size()

        self.w = s.columns
        self.h = s.lines
        self.x = 0
        self.y = 0

        self.children = []

        self.isrunning = False

        self.focused = None
        self.ee = EventEmitter()

        self.setcli(self)
    
    @classmethod
    def getcli(cls): return cls.instance
    @classmethod
    def setcli(cls, inst) -> None:
        if cls.getcli() is None:
            cls.instance = inst
    def isfocused(self, obj): return obj == self.focused
    def focus(self, obj): self.focused = obj

    def listento(self, event:str, handler):
        self.ee.on(event, handler)
        
    def addchild(self, c): self.children.append(c)
    
    def getx(self)->int: return self.x
    def gety(self)->int: return self.y
    def getw(self)->int: return self.w
    def geth(self)->int: return self.h

    def draw(self):
        for c in self.children:
            c.draw()
    
    def _thread_loop(self):
        try:
            while True:
                key = rc.readkey()

                self.ee.emit('keypress', key)
        except KeyboardInterrupt:
            self.isrunning = False

    def _startlistener(self):
        listener = Thread(target=self._thread_loop)
        self.isrunning = True
        listener.start()

    def start(self):
        self._startlistener()