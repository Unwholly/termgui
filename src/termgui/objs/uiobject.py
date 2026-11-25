import shutil
from .uistyle import UIStyle
from .cli import CLI

class UIObject:
    def __init__(self,parent = None,style:UIStyle=None):
        self.parent = parent
        if style == None:
            self.setstyle(UIStyle())
        else:
            self.setstyle(style)
        
        if self.parent is not None:
            self.style.rel(self.parent)
            self.parent.addchild(self)

        self.children = []
    
    def size(self, **kw):
        self.style.size(**kw)

        self.x = self.style.x
        self.y = self.style.y
        self.w = self.style.w
        self.h = self.style.h
    
    def pos(self, **kw):
        self.style.pos(**kw)

        self.x = self.style.x
        self.y = self.style.y
        self.w = self.style.w
        self.h = self.style.h

    def setstyle(self, style:UIStyle=None,**kw):
        if style is None:
            self.style = UIStyle(**kw)
        else:
            self.style = style
        
        self.x = self.style.x
        self.y = self.style.y
        self.w = self.style.w
        self.h = self.style.h

    def draw(self):
        for c in self.children:
            c.draw()

    def addchild(self, c): self.children.append(c)

    def focus(self): CLI.getcli().focus(self)
    def isfocused(self): return CLI.getcli().isfocused(self)

    def getx(self)->int: return self.x
    def gety(self)->int: return self.y
    def getw(self)->int: return self.w
    def geth(self)->int: return self.h

    def setx(self,v:int): self.x=v
    def sety(self,v:int): self.y=v
    def setw(self,v:int): self.w=v
    def seth(self,v:int): self.h=v
