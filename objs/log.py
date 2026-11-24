from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
from .inputeye import InputEye
import shutil

class Log(UIObject):
    def __init__(self,x:int,y:int,w:int,h:int,textcolor=Color.WHITE,bgcolor=BgColor.DEFAULT):
        super().__init__(x,y,w,h)

        if w < 0:
            if w == -1:
                self.w = shutil.get_terminal_size().columns - self.x
            else:
                self.w = shutil.get_terminal_size().columns + (w + 1)
        else:
            self.w = w
        
        if h < 0:
            if h == -1:
                self.h = shutil.get_terminal_size().lines - (shutil.get_terminal_size().lines-self.y)
            else:
                self.h = shutil.get_terminal_size().lines + (h + 1)
        else:
            self.h = h
            a=self.h#arm

        # if self.y == -1: self.y = shutil.get_terminal_size().lines

        self.color = textcolor
        self.bgcolor = bgcolor

        self.value = []
        
        self._onupdate = self.draw

        self.tsize = shutil.get_terminal_size()

    def onupdate(self, f): self._onupdate = f

    def addvalue(self,v:str|int): self.value.append(str(v))

    def draw(self,v=None,flush:bool=True):
        super().draw()

        if v is not None: self.value = v

        for i in range(min(len(self.value),self.h)):
            k = self.value[(len(self.value) - 1)-i]
            u.ssw(f'{Cursor.goto(self.y-i,self.x)}{self.bgcolor}{self.color}{k}{' '*(self.w-len(k))}{SGR.RESET}',flush=False)
        
        u.ssw(flush=flush)
    
    def focus(self):
        super().focus()

        u.ssw(f'{Cursor.goto(self.y,self.x+len(self.value))}{self.bgcolor}{self.color}')