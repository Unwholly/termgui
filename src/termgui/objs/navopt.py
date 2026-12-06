from .uiobject import UIObject
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
import shutil
from .uistyle import UIStyle as CA
from .cli import CLI
import readchar as rc
from .string import String
from .inputevent import InputEvent

class Navopt(UIObject):
    def __init__(self,parent:UIObject|CLI, oninput=None,onsubmit=None,options=[]):
        super().__init__(parent=parent)

        self.value = None

        self.addlistener(CLI.EVENT_KEYPRESS, self.onpress)

        self.oninput = oninput
        self.onsubmit = onsubmit

        self.options = options

        for o in options:
            String(parent=self, value=o)

        self.i = 0
        self.scroll = 0

    def cpos(self)->int: return self.i

    def _oninput(self, v):
        if self.i < self.scroll:
            self.scroll -= 1
        elif self.i > self.scroll + (self.h-1):
            self.scroll += 1

        self.scroll = max(min(self.scroll,len(self.children)-self.h), 0)

        self.draw(v)
        if self.oninput is not None: self.oninput(InputEvent(value=v,object=self))
    
    def _onsubmit(self, v):
        if self.onsubmit is not None: self.onsubmit(InputEvent(value=v,object=self))

    def onpress(self, key):
        if CLI.getcli().isfocused(self):
            match key:
                case rc.key.ENTER:
                    # v=self.value
                    # self.value = None
                    self._onsubmit(self.value)
                    self.i = 0
                case rc.key.UP:
                    self.i = max(0, self.i-1)
                    self.value = self.getchildbyindex(self.i).getvalue()
                    self._oninput(self.value)
                case rc.key.DOWN:
                    self.i = min(len(self.children)-1, self.i+1)
                    self.value = self.getchildbyindex(self.i).getvalue()
                    self._oninput(self.value)
            
            self._oninput(self.value)
    
    def _draw(self,v=None,flush:bool=True):
        # super().draw()
        
        if v is not None: self.value = v

        for i in range(self.scroll, self.scroll+min(len(self.children),self.h)):
            k = self.getchildbyindex(i).getvalue()
            c = self.getchildbyindex(i)
            # c.draw()
            u.ssw(f'{u.goto(self.x, self.y+(i-self.scroll))}{f'{Color.BLACK}{BgColor.WHITE}' if i == self.i else ''}{k}{' '*(self.w-len(k))}{SGR.RESET}',flush=False)

        # # reached the end, erase the bottom
        # if self.scroll == len(self.children) - self.h:
        #     for i in range(self.scroll+1,self.h):
        #         u.ssw(f'{Cursor.goto((self.y+1)+i,self.x)}{' '*self.w}{SGR.RESET}',flush=False)
        
        u.ssw(u.goto(self.x, self.y+(self.i-self.scroll)), flush=flush)

    def draw(self,v=None,flush:bool=True):
        if not self.hidden:
            self._draw(v,flush)

    def addchild(self, c):
        super().addchild(c)

        c.pos(y=len(self.children))
    
    def removeallchildren(self):
        super().removeallchildren()
        self.options = []
        self.scroll = 0
        self.i = 0
    
    def addopt(self, v):
        self.options.append(v)
        String(parent=self, value=v)
    
    def focus(self):
        super().focus()

        self.i = 0
        self.value = self.getchildbyindex(self.i).getvalue()
        # self._oninput(self.value)

        u.ssw(f'{u.goto(self.x,self.y)}')
        # u.ssw(f'{Cursor.goto(0,0)}')