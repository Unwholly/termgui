import shutil

class UIObject:
    def __init__(self,x:int,y:int,w:int=0,h:int=0):
        self.x=x
        self.y=y
        self.w=w
        self.h=h

        if self.x < 0: self.x = shutil.get_terminal_size().columns + (self.x + 1)
        if self.y < 0: self.y = shutil.get_terminal_size().lines + (self.y + 1)

    def draw(self):pass

    def focus(self):pass

    def getx(self)->int: return self.x
    def gety(self)->int: return self.y
    def getw(self)->int: return self.w
    def geth(self)->int: return self.h

    def setx(self,v:int): self.x=v
    def sety(self,v:int): self.y=v
    def setw(self,v:int): self.w=v
    def seth(self,v:int): self.h=v
