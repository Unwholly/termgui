from .utils import Utils as u

class UIStyle:
    TOPLEFT = 0
    BOTTOMLEFT = 1
    TOPRIGHT = 2
    BOTTOMRIGHT = 3

    def __init__(self,dir=None,x=0,y=0,w=0,h=0) -> None:
        if dir is None: dir = UIStyle.TOPLEFT
        self.dir = dir

        self.relo = None
            
        self.x = x
        self.y = y
        self.w = w
        self.h = h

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
            self.x = o.style.x + self.xrel
        elif self._xdir < 0:
            self.x = o.style.x + o.style.w - self.w + self.xrel
        
        if self._ydir > 0:
            self.y = o.style.y + self.yrel
        elif self._ydir < 0:
            self.y = o.style.y + o.style.h - self.h + self.yrel
        
