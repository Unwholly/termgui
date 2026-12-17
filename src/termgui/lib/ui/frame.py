from termgui import lib

UIObject = lib('ui/uiobject').UIObject
CA = lib('ui/uistyle').UIStyle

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