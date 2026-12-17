from termgui import lib

ObjectCollection = lib('ui/objectcollection').ObjectCollection
UIObject = lib('ui/uiobject').UIObject
CLI = lib('ui/cli').CLI

class ObjectGrid(ObjectCollection):
    def __init__(self,parent:UIObject|CLI):
        super().__init__(parent)

        self.style.gap = 0
        self.cw = 0

    def addchild(self, c:UIObject):
        super().addchild(c)

        c.pos(x=self.cw,y=0)
        self.cw += c.getw() + self.style.gap