import shutil
from .uiobject import UIObject
from .uistyle import UIStyle as CA

class Frame(UIObject):
    def __init__(self, parent: UIObject = None) -> None:
        super().__init__(
            parent = parent,
            style = CA(
                dir = CA.TOPLEFT,
                x = 0,
                y = 0,
            )
        )