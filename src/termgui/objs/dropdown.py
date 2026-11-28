from .uiobject import UIObject
from .navopt import Navopt
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
import shutil
from .uistyle import UIStyle as CA
from .cli import CLI
import readchar as rc

class Dropdown(UIObject):
    def __init__(self,parent:UIObject|CLI, oninput=None,onsubmit=None,options=[]):
        super().__init__(parent=parent)

        self.options = options

        self.value = None
        if len(options) > 0: self.value = options[0]
        
        self.addlistener(CLI.EVENT_KEYPRESS, self.onpress)
        # CLI.getcli().listento(CLI.EVENT_AFTERKEYPRESS, self.onafterpress)

        self.opt=Navopt(self, oninput=self._oninput,onsubmit=self._onsubmit,options=options)
        self.opt.hide()
        self.opt.pos(y=1)
        self.opt.size(w=self.w, h=self.h)

        self.oninput = oninput
        self.onsubmit = onsubmit

    def cpos(self)->int: return self.i

    def _oninput(self, v):
        # self.draw(v)
        if self.oninput is not None: self.oninput(v)
    
    def _onsubmit(self, v):
        self.value = v
        self.opt.hide()
        self.focus()
        self.draw()
        if self.onsubmit is not None: self.onsubmit(v)

    def onpress(self, key):
        if CLI.getcli().isfocused(self):
            match key:
                case rc.key.ENTER:
                    self.opt.show()
                    self.opt.focus()
                # case rc.key.UP:
                #     self.i = max(0, self.i-1)
                #     self.value = self.getchildbyindex(self.i).getvalue()
                #     self._oninput(self.value)
                # case rc.key.DOWN:
                #     self.i = min(len(self.children)-1, self.i+1)
                #     self.value = self.getchildbyindex(self.i).getvalue()
                #     self._oninput(self.value)
            
            # self._oninput(self.value)
    
    # def onafterpress(self, key):
    #     if CLI.getcli().isfocused(self.opt):
    #         match key:
    #             case rc.key.ENTER:
    #                 pass
    #                 # self.opt.hide()
    #                 # self.focus()

    def _draw(self,v=None):
        # super().draw()

        u.ssw(f'{u.goto(self.x,self.y)}{Color.BLACK}{BgColor.WHITE}{self.value}{' '*(self.w-len(self.value))}{SGR.RESET}',flush=False)

        self.opt.draw()

        u.ssw(u.goto(self.x,self.y))
        
        # u.ssw(Cursor.goto((self.y+1)+(self.i-self.scroll),self.x), flush=flush)

    def draw(self,v=None):
        if not self.hidden:
            self._draw(v)

    def addchild(self, c):
        super().addchild(c)

        c.pos(y=len(self.children))

    def addopt(self, v):
        if self.value is None: self.value = v
        self.opt.addopt(v)
        self.options.append(v)
    
    def focus(self):
        super().focus()

        # self.value = self.options[0]

        u.ssw(f'{Cursor.goto(self.y,self.x)}')