from termgui import lib

UIObject = lib('ui/uiobject').UIObject
u = lib('ui/utils').Utils

from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi

class Div(UIObject):
    def __init__(self,x:int,y:int,w:int,h:int,textcolor='',bgcolor=''):
        super().__init__(x,y,w,h)

        self.color = textcolor
        self.bgcolor = bgcolor

        self.children = []
    
    def draw(self):
        super().draw()

        u.ssw(f'{u.goto(self.x,self.y)}{self.bgcolor}{self.color}{self.value}{SGR.RESET}')
    
    def erase(self): pass

    def addchild(self,c:UIObject):
        self.children.append(c)