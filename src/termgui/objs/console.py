from .uiobject import UIObject
from .cli import CLI
from ansicli import Color, BgColor, Cursor, Erase, SGR, Ansi
from .utils import Utils as u
from .uistyle import UIStyle as CA
from .textbox import Textbox
from .log import Log
from .string import String
import threading
import readchar as rc
from pathlib import Path

class Console(UIObject):
    def __init__(self,parent:UIObject|CLI, oninput=None,onsubmit=None, prompt:str='', ECHOINPUT:bool=True, tabcomplete=None):
        super().__init__(parent=parent)

        self.input = Textbox(self, oninput=self._oninput, onsubmit=self._onsubmit)
        self.input.pos(x=len(prompt))
        self.input.size(w=u.getw(),h=1)
        self.log = Log(self)
        self.log.size(w=u.getw(),h=0)
        self.prompt = String(self, value=prompt)

        self.tabcomplete = tabcomplete
        self.tabidx = 0
        self.tabvalue = None
        if self.tabcomplete is not None:
            self.input.bind(rc.key.TAB, self._tabcomplete)

        self.oninput = oninput
        self.onsubmit = onsubmit

        self.ECHOINPUT = ECHOINPUT

        self.reposition()

    def _onsubmit(self,e):
        if self.ECHOINPUT: self.echo(f'{self.prompt.getansivalue()}{e.value}')
        if self.onsubmit is not None: self.onsubmit(e)
    
    def _oninput(self,e):
        if e.key != rc.key.TAB: self.tabvalue = None
        if self.oninput is not None: self.oninput(e)
    
    def _tabcomplete(self):
        if self.tabvalue is None:
            self.tabvalue = self.input.value
            self.tabidx = 0
        self.input.value = self.tabcomplete(self.tabvalue, Path.cwd(), self.tabidx)
        self.tabidx += 1
    
    def remove(self):
        super().remove()
        self.input = None
        self.prompt = None
        self.log = None

    def focus(self):
        self.input.focus()
    
    # def draw(self):
    #     print(self.input.getx(), self.input.gety(), u.getw(), u.geth())

    def reposition(self):
        if len(self.log.value)+self.log.gety() >= (u.height()):
            self.log.size(h=u.height()+self.log.gety() - 1)
            self.prompt.pos(x=0, y=self.log.gety()+u.geth()-1)
            self.input.pos(x=self.prompt.getw(), y=self.log.gety()+u.geth()-1)
        else:
            self.log.size(h=len(self.log.value))
            self.prompt.pos(y=self.log.gety()+self.log.geth())
            self.input.pos(x=self.prompt.getw(), y=self.log.gety()+self.log.geth())
        
    def setprompt(self, v:str):
        self.prompt.value = v
        self.prompt.size(w=len(v))
        self.input.pos(x=self.prompt.getw())
        self.input.size(w=u.getw()-self.prompt.getw())
        self.draw()
    
    def echo(self, v):
        self.log.log(v)
        self.reposition()
        self.draw()
    
    def echolines(self, v):
        for l in v:
            self.log.log(l)

        self.reposition()
        self.draw()
    
    def error(self, v): self.echo(f'{Color.RED}{v}{SGR.RESET}')

    def readvalue(self):
        oldsubmit = self.onsubmit

        submittedvalue = None

        def alt(e):
            nonlocal submittedvalue
            submittedvalue = e.value
            self.onsubmit = oldsubmit

        self.onsubmit = alt
        return submittedvalue