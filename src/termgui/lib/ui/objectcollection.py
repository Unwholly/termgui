from termgui import lib

UIObject = lib('ui/uiobject').UIObject
UIStyle = lib('ui/uistyle').UIStyle
CLI = lib('ui/cli').CLI

class ObjectCollection(UIObject):
    def __init__(self,parent:UIObject|CLI, style:UIStyle=None, *children:UIObject):
        super().__init__(parent, style=style)

        for c in children: self.addchild(c)