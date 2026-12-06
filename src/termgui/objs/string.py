from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
from .uistyle import UIStyle as CA
from .cli import CLI

class String(UIObject):
    def __init__(self,parent:UIObject|CLI, value:str|int="",style=None):
        if style is not None: style.w = len(value)
        else: style = CA(w=len(value))
        super().__init__(
            parent,
            style = style
        )

        self.size(w=len(value),h=1)

        self.value = str(value)
    
    def _draw(self,flush:bool=True):
        super()._draw()

        u.ssw(f'{u.goto(self.x,self.y)}{self.getansivalue()}',flush=flush)
    
    def draw(self,flush:bool=True):
        if not self.hidden:
            self._draw(flush)
    
    def erase(self): pass