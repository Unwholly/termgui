from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
import shutil
from .uistyle import UIStyle as CA
from .cli import CLI
import readchar as rc
from .inputevent import InputEvent

class Textbox(UIObject):
    def __init__(self,parent:UIObject|CLI, oninput=None,onsubmit=None):
        super().__init__(parent=parent)

        self.value = ''

        self.fillchar = ' '
        
        self.addlistener(CLI.EVENT_KEYPRESS, self.onpress)

        self.oninput = oninput
        self.onsubmit = onsubmit

        self.ALLOW_UNPRINTABLE = False

        self.binds = {}

        self.i = 0

    def cpos(self)->int: return self.i

    def bind(self, key, f): self.binds[key] = f
    def unbind(self, key): del self.binds[key]

    def remove(self):
        self.binds = {}
        super().remove()

    def _inschar(self,ch:str): self.value = self.value[:self.i] + ch + self.value[self.i:]

    def _oninput(self, v, k):
        self.draw(v)
        if self.oninput is not None: self.oninput(InputEvent(value=v,object=self,key=k))
    
    def _onsubmit(self, v):
        self.draw()
        if self.onsubmit is not None: self.onsubmit(InputEvent(value=v,object=self))
    
    def onpress(self, key):
        if self.isfocused():
            match key:
                case rc.key.ENTER:
                    v=self.value
                    self.value = ''
                    self.i = 0
                    self._onsubmit(v)
                case rc.key.BACKSPACE:
                    if len(self.value) > 0:
                        self.value = self.value[:self.i-1] + self.value[self.i:]
                        self.i = max(0, self.i-1)
                case rc.key.LEFT:
                    self.i = max(0, self.i-1)
                case rc.key.RIGHT:
                    self.i = min(len(self.value), self.i+1)
                case _:
                    if key.isprintable() and not self.ALLOW_UNPRINTABLE:
                        self._inschar(key)
                        self.i += 1

            if key in self.binds: self.binds[key]()
            
            self._oninput(self.value, key)
    
    def remove(self):
        self.erase()
        self.value = ''
        super().remove()

    def _draw(self,v=None,flush:bool=True):
        if v is not None: self.value = v

        u.ssw(f'{u.goto(self.x,self.y)}{self.value}{self.fillchar*(self.w-len(self.value))}{SGR.RESET}{u.goto(self.x+self.cpos(), self.y)}',flush=flush)
    def draw(self,v=None,flush:bool=True):
        if not self.hidden:
            self._draw(v,flush)
    
    def focus(self):
        super().focus()

        u.ssw(f'{u.goto(self.x+len(self.value),self.y)}')