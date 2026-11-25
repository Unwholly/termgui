import shutil
from .uiobject import UIObject
from .uistyle import UIStyle as CA

class CLI(UIObject):
    def __init__(self) -> None:
        s = shutil.get_terminal_size()

        super().__init__(style = CA(
            dir = CA.TOPLEFT,
            w = s.columns,
            h = s.lines,
            x = 0,
            y = 0,
        ))

    def start(self):
        pass