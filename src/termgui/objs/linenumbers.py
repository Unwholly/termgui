from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
import shutil
from .uistyle import UIStyle as CA
from .cli import CLI
import readchar as rc
from .inputevent import InputEvent

class LineNumbers(UIObject):
    def __init__(self,parent:UIObject|CLI, style:CA=None, attach:UIObject=None):
        super().__init__(parent=parent,style=style)

        self.line = 0
        self.lines = 0

        self.fillchar = ' '

        self.scroll = 0
        if attach is None: self.attached = None
        else: self.attachto(attach)
    
    def remove(self):
        self.attached = None
        super().remove()
    
    def setline(self, n:int): self.line = n
    def setlines(self, n:int): self.lines = n
    def attachto(self, o:UIObject):
        self.attached = o
        self.lines = len(o.lines)
        try:
            self.line = o.line
        except:
            self.line = o.ln
        
        self.scroll = o.scroll
        # o.zone

    def follow(self):
        self.lines = len(self.attached.lines)
        try:
            self.line = self.attached.line
        except:
            self.line = self.attached.ln
        
        self.scroll = self.attached.scroll

        self.draw()
        self.attached.focus()
    
    def _follow(self, e):
        if self.attached is not None: self.follow()

    def _draw(self,flush:bool=True):
        for i in range(self.scroll, self.scroll+min(self.lines,self.h)):
            u.ssw(f'{u.goto(self.x, self.y+(i-self.scroll))}{' '*(self.w-len(str(i))-2)}{self.style.asansi()}{i}{SGR.RESET} ',flush=False)
        
        u.ssw(u.goto(self.x, self.y+(self.line-self.scroll)), flush=flush)

    def draw(self,flush:bool=True):
        if not self.hidden:
            self._draw(flush)