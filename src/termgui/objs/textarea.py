from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
import shutil
from .uistyle import UIStyle as CA
from .cli import CLI
import readchar as rc
from .inputevent import InputEvent

class Textarea(UIObject):
    def __init__(self,parent:UIObject|CLI, oninput=None):#,onsubmit=None):
        super().__init__(parent=parent)

        self.value = ''
        self.lines = []

        self.fillchar = ' '
        
        self.addlistener(CLI.EVENT_KEYPRESS, self.onpress)

        self.oninput = oninput
        # self.onsubmit = onsubmit

        self.ALLOW_UNPRINTABLE = False

        self.ln = 0
        self.col = 0
        self.i = 0
        self.scroll = 0

        self.binds = {}
    
    def loadlines(self, lines:list):
        self.lines = lines
        self.value = ''
        self.ln = 0
        self.col = 0
        self.i = 0
        self.scroll = 0

    def cpos(self)->int: return self.col

    # def _inschar(self,ch:str): self.value = self.value[:self.i] + ch + self.value[self.i:]
    def _inschar(self,ch:str):
        self.lines[self.ln] = self.lines[self.ln][:self.col] + ch + self.lines[self.ln][self.col:]

    def _oninput(self, v):
        if self.ln < self.scroll:
            self.scroll -= 1
        elif self.ln > self.scroll + (self.h-1):
            self.scroll += 1

        self.scroll = max(min(self.scroll,len(self.lines)-self.h), 0)

        self.draw(v)
        if self.oninput is not None: self.oninput(InputEvent(value=v, object=self))
    
    # def _onsubmit(self, v):
    #     if self.onsubmit is not None: self.onsubmit(v)

    def bind(self, key, f): self.binds[key] = f
    def unbind(self, key): del self.binds[key]

    def remove(self):
        self.binds = {}
        super().remove()

    def onpress(self, key):
        if self.isfocused():
            match key:
                case rc.key.ENTER:
                    line = self.lines[self.ln]
                    end = line[:self.col]
                    self.lines[self.ln] = line[self.col:]
                    self.lines.insert(self.ln, end)
                    self.col = 0
                    self.ln += 1
                case rc.key.BACKSPACE:
                    if self.col == 0:
                        self.lines.pop(self.ln)
                        self.ln -= 1
                        self.col = len(self.lines[self.ln])
                    else:
                        self.lines[self.ln] = self.lines[self.ln][:self.col-1] + self.lines[self.ln][self.col:]
                        self.col = max(0, self.col-1)
                case rc.key.LEFT:
                    self.col = max(0, self.col-1)
                case rc.key.RIGHT:
                    self.col = min(len(self.lines[self.ln]), self.col+1)
                case rc.key.UP:
                    self.ln = max(0, self.ln-1)
                    self.col = min(len(self.lines[self.ln]), self.col)
                case rc.key.DOWN:
                    self.ln = min(len(self.lines)-1, self.ln+1)
                    self.col = min(len(self.lines[self.ln]), self.col)
                case _:
                    if key.isprintable() and not self.ALLOW_UNPRINTABLE:
                        self._inschar(key)
                        self.col += 1
            
            if key in self.binds: self.binds[key]()
            
            self._oninput('\n'.join(self.lines))

    def _draw(self,v=None,flush:bool=True):
        if v is not None: self.value = v

        for i in range(self.scroll, self.scroll+min(len(self.lines),self.h)):
            k = self.lines[i]
            # c.draw()
            # u.ssw(f'{u.goto(self.x, self.y+(i-self.scroll))}{f'{Color.BLACK}{BgColor.WHITE}' if i == self.i else ''}{k}{' '*(self.w-len(k))}{SGR.RESET}',flush=False)
            u.ssw(f'{u.goto(self.x, self.y+(i-self.scroll))}{k}{' '*(self.w-len(k))}{SGR.RESET}',flush=False)
        
        u.ssw(u.goto(self.x+self.col, self.y+(self.ln-self.scroll)), flush=flush)

        # u.ssw(f'{u.goto(self.x,self.y)}{self.value}{self.fillchar*(self.w-len(self.value))}{SGR.RESET}{u.goto(self.x+self.cpos(), self.y)}',flush=flush)

    def draw(self,v=None,flush:bool=True):
        if not self.hidden:
            self._draw(v,flush)
    
    def focus(self):
        super().focus()

        u.ssw(u.goto(self.x+self.col, self.y+(self.ln-self.scroll)))
        # u.ssw(f'{u.goto(self.x+self.col,self.y+self.ln)}')