from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u

class Screen(UIObject):
    ctr = 0
    activescreen = 0

    def __init__(self,*children):
        super().__init__(0,0,0,0)
        
        self.id = Screen.ctr
        Screen.ctr += 1

        self.children = list(children)
    
    def addchild(self,c:UIObject):
        self.children.append(c)
    
    def addchildren(self,*c:UIObject):
        for ch in c: self.addchild(ch)
    
    def getchildren(self)->list[UIObject]: return self.children

    def setactive(self):
        Screen.activescreen = self.id
        
    def isactive(self)->bool:
        return self.id == self.activescreen
        
    def draw(self):
        super().draw()

        for c in self.getchildren(): c.draw(flush=False)
        u.ssw()
    
    def erase(self): u.clrscreen()