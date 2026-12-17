from termgui import lib
u = lib('ui/utils').Utils

from ansicli import Color, BgColor, Ansi, SGR
from ansicli.ansi import AnsiStyle as AS

class UIStyle:
    TOPLEFT = 0
    BOTTOMLEFT = 1
    TOPRIGHT = 2
    BOTTOMRIGHT = 3

    def __init__(self,
                dir=None,
                x=0, y=0, 
                w=0, h=0,
                gap=0,
                color=Color.DEFAULT,
                bgcolor=BgColor.DEFAULT,
                underline=False,
                italic=False,
                bold=False,
                strikethrough=False,
                invert=False,
                dim=False
        ) -> None:

        if dir is None: dir = UIStyle.TOPLEFT
        self.dir = dir

        self.color = color
        self.bgcolor = bgcolor
        self.underline=underline
        self.italic=italic
        self.bold=bold
        self.strikethrough=strikethrough
        self.invert=invert
        self.dim=dim

        self.relo = None
            
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.gap = gap

        self.pos()

        self.xrel = x * self._xdir
        self.yrel = y * self._ydir
    
    def size(self, w=None,h=None):
        if w is not None: self.w = w
        if h is not None: self.h = h

        if self.relo is not None:
            self.rel(self.relo)
            
    def pos(self, dir=None,x=None,y=None):
        if dir is not None: self.dir = dir

        match self.dir:
            case UIStyle.TOPLEFT:
                self._xdir = 1
                self._ydir = 1
            case UIStyle.BOTTOMLEFT:
                self._xdir = 1
                self._ydir = -1
            case UIStyle.TOPRIGHT:
                self._xdir = -1
                self._ydir = 1
            case UIStyle.BOTTOMRIGHT:
                self._xdir = -1
                self._ydir = -1

        if x is not None: self.xrel = x * self._xdir
        if y is not None: self.yrel = y * self._ydir
        
        if self.relo is not None:
            self.rel(self.relo)
    
    def rel(self,o):
        self.relo = o

        if self._xdir > 0:
            self.x = o.getx() + self.xrel
        elif self._xdir < 0:
            self.x = o.getx() + o.getw() - self.w + self.xrel
        
        if self._ydir > 0:
            self.y = o.gety() + self.yrel
        elif self._ydir < 0:
            self.y = o.gety() + o.geth() - (self.h - 1) + self.yrel
        
    def asansi(self):
        s1 = f'{f'{AS.BOLD};' if self.bold else ''}{f'{AS.DIM};' if self.dim else ''}{f'{AS.ITALIC};' if self.italic else ''}{f'{AS.UNDER};' if self.underline else ''}{f'{AS.STRK};' if self.strikethrough else ''}{f'{AS.INV};' if self.invert else ''}'
        if s1 != '': s1 = f'{Ansi.CSI}{s1[:len(s1)-1]}m'
        return f'{s1}{self.color}{self.bgcolor}'