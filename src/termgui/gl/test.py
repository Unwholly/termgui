from termgl import TermGL as gl
import readchar as rc
from threading import Thread
from pyee.base import EventEmitter
import math, shutil

gl.clearscreen()
gl.setcolor(100,200,50)
gl.IGNORE_OUT_OF_BOUNDS = True

class Camera:
    def __init__(self, x, y, z, fl):
        self.x = x
        self.y = y
        self.z = z
        self.fl = fl

        self.rotx = 0
        self.roty = 0
        # self.rotz = 0

        self.rotspeed = 10
        self.movespeed = 6
    
    def pos(self)->tuple[int|float]: return (self.x,self.y,self.z)
    def rot(self)->tuple[int|float]: return (self.rotx,self.roty)

class Vert:
    def __init__(self, x:int, y:int, z:int):
        self._x = x
        self._y = y
        self._z = z

        # with transformations
        self.x = self._x
        self.y = self._y
        self.z = self._z
    
    def translate(self, tx:int=0,ty:int=0,tz:int=0):
        self.x = self._x + tx
        self.y = self._y + ty
        self.z = self._z + tz
    
    def rx(self, a:int):
        self.y = self.y * math.cos(a) - self.z * math.sin(a)
        self.z = self.y * math.sin(a) - self.z * math.cos(a)
    def ry(self, a:int):
        self.x = self.z * math.sin(a) - self.x * math.cos(a)
        self.z = self.z * math.cos(a) - self.x * math.sin(a)
    def rz(self, a:int):
        self.x = self.x * math.cos(a) - self.y * math.sin(a)
        self.y = self.x * math.sin(a) - self.y * math.cos(a)
    
    def perspective(self, fl:int):
        self.x *= fl/self.z
        self.y *= fl/self.z
        self.z = 0
    
    def termpos(self):
        w,h = shutil.get_terminal_size()

        self.x += w/2
        self.y += h
    
    def pos(self)->tuple[int|float]: return (self.x,self.y,self.z)
    
    # def rotate(self, rx:int=0,ry:int=0,rz:int=0):

class Cube:
    def __init__(self, cx, cy, cz, l):
        self.cx = cx
        self.cy = cy
        self.cz = cz
        self.len = l

        D = l/2

        self.vertices = [
            [Vert(cx-D,cy+D,cz)]
        ]

cam = Camera(0,0,0,10)
v = Vert(0,0,1)

# gl.ssw(f'\x1b[8;{100};{300}t')

def frame():
    gl.clearscreen()
    gl.drawing = False
    v.translate(cam.x,cam.y,cam.z)
    v.ry(cam.rotx)
    v.rx(cam.roty)
    # v.perspective(cam.fl)
    v.termpos()
    # w,h = shutil.get_terminal_size()

    # print(v.pos(), cam.pos(), cam.rot())
    gl.draw3dcube(v.x,v.y,v.z,10,cam.fl)
    gl.drawing = True
    gl.drawscreen()

ee = EventEmitter()

@ee.on('press')
def on_press(key):
    match key:
        case rc.key.LEFT:
            cam.rotx += cam.rotspeed
            # cam.rotx = cam.rotx % 360
        case rc.key.RIGHT:
            cam.rotx -= cam.rotspeed
            # cam.rotx = cam.rotx % 360
        case rc.key.UP:
            cam.roty += cam.rotspeed
            # cam.roty = cam.roty % 360
        case rc.key.DOWN:
            cam.roty -= cam.rotspeed
            # cam.roty = cam.roty % 360
        case 'a':
            # cam.x -= cam.movespeed
            cam.x -= math.cos(cam.rotx)*cam.movespeed
            cam.z += math.sin(cam.rotx)*cam.movespeed
        case 'd':
            cam.x += math.cos(cam.rotx)*cam.movespeed
            cam.z -= math.sin(cam.rotx)*cam.movespeed
        case 'w':
            cam.z -= math.cos(cam.rotx)*cam.movespeed
            cam.x += math.sin(cam.rotx)*cam.movespeed
        case 's':
            cam.z += math.cos(cam.rotx)*cam.movespeed
            cam.x -= math.sin(cam.rotx)*cam.movespeed
        case 'q':
            cam.y += cam.movespeed
        case 'e':
            cam.y -= cam.movespeed
    
    frame()
    
def thread_loop():
    r = True
    try:
        while r:
            key = rc.readkey()

            ee.emit('press', key)
    except KeyboardInterrupt: r = False
    
def startlistener():
    listener = Thread(target=thread_loop)
    listener.start()

startlistener()

frame()