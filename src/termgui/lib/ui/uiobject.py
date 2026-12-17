from termgui import lib

UIStyle = lib('ui/uistyle').UIStyle
CLI = lib('ui/cli').CLI
u = lib('ui/utils').Utils

from ansicli import Ansi, SGR

class UIObject:
    def __init__(self,parent = None,style:UIStyle=None):
        self.parent = parent
        self.cid = 0
        self.idcounter = -1
        if style == None:
            self.setstyle(UIStyle())
        else:
            self.setstyle(style)
        
        self.value = None
        self.vars = {}

        self.hidden = False
        
        if self.parent is not None:
            self.style.rel(self.parent)
            self.childid = self.parent.addchild(self)

        self.children = []
        self.childmap = {}

        self.listeners = {}
        # self.listen()

    def set(self, var:str, val): self.vars[var] = val
    def get(self, var:str): return self.vars.get(var)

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

    def _draw(self):
        for c in self.getchildren():
            c.draw()
    
    def draw(self):
        if not self.hidden:
            self._draw()
    
    def erase(self): u.ssw(f'{u.goto(self.x,self.y)}{f'{' '*self.w}{Ansi.LF}{Ansi.CR}'*self.h}')

    def getchildbyid(self, cid:str|int): return self.childmap[str(cid)]
    def getchildbyindex(self, i:int): return self.childmap[self.children[i]]
    def getchildren(self): return [self.childmap[cid] for cid in self.children]
    def getparent(self): return self.parent
    def getroot(self):
        if self.parent is not None: return self.parent.getroot()
        else: return self

    def addchild(self, c)->int:
        self.idcounter += 1
        c.cid = self.idcounter
        self.children.append(str(self.idcounter))
        self.childmap[str(self.idcounter)] = c
        return self.idcounter
    def removechild(self, cid:str|int):
        self.children.pop(self.children.index(str(cid)))
        self.childmap[cid] = None
        del self.childmap[str(cid)]
    def remove(self):
        self.unlisten()
        self.unfocus()
        self.removeallchildren()
        self.parent.removechild(self.cid)
    def removeallchildren(self):
        for c in self.getchildren():
            c.remove()
        
        self.idcounter = -1

    def hide(self):
        self.hidden = True
        self.erase()
    def show(self):
        self.hidden = False
        self.draw()
    def focus(self):
        CLI.getcli().focus(self)
        self.listen()
    def unfocus(self):
        self.unlisten()
    def isfocused(self): return CLI.getcli().isfocused(self)

    def addlistener(self, e, h): self.listeners[e] = h

    def listen(self):
        for e, l in self.listeners.items():
            CLI.getcli().listento(e, l)
    def unlisten(self):
        for e, l in self.listeners.items():
            CLI.getcli().unlisten(e, l)

    def getvalue(self): return self.value
    def getansivalue(self): return f'{self.style.asansi()}{self.getvalue()}{SGR.RESET}'

    def getx(self)->int: return self.x
    def gety(self)->int: return self.y
    def getw(self)->int: return self.w
    def geth(self)->int: return self.h

    def setx(self,v:int): self.x=v
    def sety(self,v:int): self.y=v
    def setw(self,v:int): self.w=v
    def seth(self,v:int): self.h=v
