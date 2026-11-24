from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
from .inputeye import InputEye
import shutil

class Textbox(UIObject):
    def __init__(self,x:int,y:int,w:int,fillchar=' ',textcolor=Color.BLACK,bgcolor=BgColor.WHITE):
        super().__init__(x,y)

        if w < 0:
            if w == -1:
                self.w = shutil.get_terminal_size().columns - self.x
            else:
                self.w = shutil.get_terminal_size().columns + (w + 1)
        else:
            self.w = w

        # if self.y == -1: self.y = shutil.get_terminal_size().lines

        self.color = textcolor
        self.bgcolor = bgcolor
        self.fillchar = fillchar

        self.value = ''

        self.eye = InputEye()

        self.onupdate(self.draw)

        self.tsize = shutil.get_terminal_size()
    
    def onsubmit(self, f): self.eye.onsubmit(f)
    def onupdate(self, f): self.eye.onupdate(f)

    def pause(self): self.eye.pause()
    def unpause(self): self.eye.unpause()

    def draw(self,v=None,flush:bool=True):
        super().draw()

        if v is not None: self.value = v

        # utils.ssw(f'{self.bgcolor}{self.value}{Color.OFF}')
        u.ssw(f'{Cursor.goto(self.y,self.x)}{self.bgcolor}{self.color}{self.value}{self.fillchar*(self.w-len(self.value))}{SGR.RESET}{Cursor.goto(self.y,self.x+self.eye.pos())}',flush=flush)
    
    def focus(self):
        super().focus()

        u.ssw(f'{Cursor.goto(self.y,self.x+len(self.value))}{self.bgcolor}{self.color}')

    def connect(self, inp:InputEye):
        pass

    # def onsubmit(self, func):
    #     def inner():
    #         # do whatever
    #         func()
    #         # do whatever else
        
    #     return inner
    
    # def upd(self):
    #     u.ssw(Ansi.CR)
    #     u.ssw(Erase.ER2EOL)
    #     u.ssw(self.inp)
    #     u.ssw(Ansi.CR)
    #     if self.i > 0: u.ssw(Cursor.right(self.i))

    #     sys.stdout.flush()