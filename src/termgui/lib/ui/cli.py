import shutil
import readchar as rc
from threading import Thread
from pyee.base import EventEmitter

class CLIStopException(Exception): pass

class CLI:
    instance = None
    processes = []

    EVENT_KEYPRESS = 'keypress'
    EVENT_AFTERKEYPRESS = 'afterkeypress'

    def __init__(self) -> None:
        s = shutil.get_terminal_size()

        self.w = s.columns
        self.h = s.lines
        self.x = 0
        self.y = 0

        self.idcounter = -1
        self.children = []
        self.childmap = {}

        self.vars = {}

        self.isrunning = False
        self.stopflag = False
        self.hidden = False

        self.focused = None
        self.ee = EventEmitter()

        CLI.setcli(self)
    
    @classmethod
    def getcli(cls): return cls.instance # type: ignore
    @classmethod
    def setcli(cls, inst) -> None:
        cls.instance = inst
        # if cls.getcli() is None:
    
    def isinstance(self): return self.instance is self
    
    def isfocused(self, obj): return obj is self.focused
    def focus(self, obj):
        if self.focused is not None and self.focused is not obj: self.focused.unfocus()
        self.focused = obj

    def listento(self, event:str, handler):
        self.ee.on(event, handler)
    def unlisten(self, event:str, handler):
        self.ee.remove_listener(event, handler)
    def removealllisteners(self): self.ee.remove_all_listeners()
    
    def set(self, var:str, val): self.vars[var] = val
    def get(self, var:str): return self.vars.get(var)
        
    def getchildbyid(self, cid:str|int): return self.childmap[str(cid)]
    def getchildbyindex(self, i:int): return self.childmap[self.children[i]]
    def getchildren(self): return [self.childmap[cid] for cid in self.children]
    def getroot(self): return self

    def addchild(self, c)->int:
        self.idcounter += 1
        c.cid = self.idcounter
        self.children.append(str(self.idcounter))
        self.childmap[str(self.idcounter)] = c
        return self.idcounter
    def removechild(self, cid:str|int):
        self.children.pop(self.children.index(str(cid)))
        del self.childmap[str(cid)]
        # self.childmap[cid] = None
    def remove(self):
        self.parent.removechild(self.cid)
    
    def getx(self)->int: return self.x
    def gety(self)->int: return self.y
    def getw(self)->int: return self.w
    def geth(self)->int: return self.h

    def _draw(self):
        for c in self.getchildren():
            c.draw()
        
    def draw(self):
        if not self.hidden: 
            self._draw()
    
    def _thread_loop(self):
        try:
            while not self.stopflag:
                if self.isinstance():
                    key = rc.readkey()
                    
                    if self.isinstance(): ee = self.ee
                    else: ee = self.getcli().ee

                    ee.emit('keypress', key)
                    ee.emit('afterkeypress', key)
                    # if key == rc.key.CTRL_C: raise KeyboardInterrupt

                    # ee = self.ee

        except (KeyboardInterrupt, CLIStopException):
            self.isrunning = False

    def _startlistener(self):
        self.listener = Thread(target=self._thread_loop)
        self.isrunning = True
        self.listener.start()

    def start(self):
        self._startlistener()
    
    def stop(self):
        if self.isrunning:
            self.stopflag = True
            self.removealllisteners()
            # raise CLIStopException