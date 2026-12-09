from .objectcollection import ObjectCollection
from .uiobject import UIObject
from .cli import CLI
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u

class ObjectGrid(ObjectCollection):
    def __init__(self,parent:UIObject|CLI):
        super().__init__(parent)

        self.style.gap = 0
        self.cw = 0

    def addchild(self, c:UIObject):
        super().addchild(c)

        c.pos(x=self.cw,y=0)
        self.cw += c.getw() + self.style.gap