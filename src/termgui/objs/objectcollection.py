from .uiobject import UIObject
from .uistyle import UIStyle
from .cli import CLI
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u

class ObjectCollection(UIObject):
    def __init__(self,parent:UIObject|CLI, style:UIStyle=None, *children:UIObject):
        super().__init__(parent, style=style)

        for c in children: self.addchild(c)