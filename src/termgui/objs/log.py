from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
import shutil
from .cli import CLI

class Log(UIObject):
    def __init__(self,parent:UIObject|CLI,onlog=None):
        super().__init__(parent=parent)

        self.value = []
        
        self.onlog = onlog

        # self.tsize = shutil.get_terminal_size()

    def _onlog(self, v):
        self.draw()
        if self.onlog is not None: self.onlog(v)

    def log(self,v:str|int):
        self.value.append(str(v))
        self._onlog(v)

    def draw(self,v=None,flush:bool=True):
        super().draw()

        if v is not None: self.value = v

        # l = u.lastpos

        for i in range(min(len(self.value),self.h)):
            k = self.value[(len(self.value) - 1)-i]
            u.ssw(f'{u.goto(self.x, (self.y+self.h)-(i+1))}{k}{' '*(self.w-len(k))}{SGR.RESET}',flush=False)
        
        # u.ssw(u.goto(*l),flush=False)
        
        u.ssw(flush=flush)
    
    # def focus(self):
    #     super().focus()

    #     u.ssw(f'{Cursor.goto(self.y,self.x+len(self.value))}{self.bgcolor}{self.color}')