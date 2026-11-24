from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u

class String(UIObject):
    def __init__(self,x:int,y:int,v:str|int,textcolor='',bgcolor=''):
        super().__init__(x,y,len(str(v)),1)

        self.color = textcolor
        self.bgcolor = bgcolor
        self.value = str(v)
    
    def draw(self,flush:bool=True):
        super().draw()

        u.ssw(f'{Cursor.goto(self.y,self.x)}{self.bgcolor}{self.color}{self.value}{SGR.RESET}',flush=flush)
    
    def erase(self): pass