from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
from .uistyle import UIStyle as CA
from .cli import CLI

class String(UIObject):
    def __init__(self,parent:UIObject|CLI, value:str|int=""):
        self.value = str(value)

        super().__init__(
            parent,
            style = CA(
                w = len(self.value),
                h = 1
            )
        )

    def draw(self,flush:bool=True):
        super().draw()

        u.ssw(f'{Cursor.goto(self.y,self.x)}{self.value}{SGR.RESET}',flush=flush)
    
    def erase(self): pass