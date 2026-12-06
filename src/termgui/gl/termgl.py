import ansicli as AC
import shutil, sys
import numpy as np

class TermGL:
    IGNORE_OUT_OF_BOUNDS = False
    ENABLE_ANTI_ALIASING = False
    drawing = True

    color_r = -1
    color_g = -1
    color_b = -1
    color_rgb = (color_r, color_g, color_b)
    color_ansi = ''
    width = shutil.get_terminal_size().columns
    height = shutil.get_terminal_size().lines
    pixels = np.zeros((width, height*2, 3), dtype=np.uint8)

    @staticmethod
    def ssw(v,flush:bool=True):
        sys.stdout.write(v)
        if flush: sys.stdout.flush()
    
    @staticmethod
    def flush():
        sys.stdout.flush()
    
    @staticmethod
    def goto(x,y)->str:
        w,h = shutil.get_terminal_size()
        y = int(y)//2
        
        if (int(x) < 0 or int(x) >= w) or (int(y) < 0 or int(y) >= w) and not TermGL.IGNORE_OUT_OF_BOUNDS: raise IndexError('Pixel coordinate out of bounds!')
        return AC.Cursor.goto(int(y)+1,int(x)+1)
    
    @staticmethod
    def clearscreen():
        TermGL.width = shutil.get_terminal_size().columns
        TermGL.height = shutil.get_terminal_size().lines
        TermGL.ssw(AC.Erase.ERSCREEN)
        TermGL.pixels = np.zeros((TermGL.width, TermGL.height*2, 3), dtype=np.uint8)

    @staticmethod
    def setcolor(r,g,b):
        r,g,b = int(r), int(g), int(b)
        TermGL.color_r, TermGL.color_g, TermGL.color_b = r,g,b
        TermGL.bgcolor_ansi = AC.BgColor.colrgb(r,g,b)
        TermGL.color_ansi = AC.Color.colrgb(r,g,b)
        TermGL.color_rgb = (r,g,b)
    
    @staticmethod
    def setpixel(x,y,c:tuple[int,int,int]):
        x,y = int(x),int(y)
        TermGL.pixels[x,y] = c
    @staticmethod
    def getpixel(x,y):
        x,y = int(x),int(y)
        return TermGL.pixels[x,y]
    
    @staticmethod
    def _drawpixel(x,y,flush:bool=True):
        x,y = int(x),int(y)

        TermGL.ssw(f'{TermGL.goto(x,y)}{AC.Color.colrgb(*TermGL.getpixel(x,y-y%2))}{AC.BgColor.colrgb(*TermGL.getpixel(x,y+(1-y%2)))}{'\u2580'}{AC.Color.OFF}{AC.BgColor.OFF}',flush=flush)
    
    @staticmethod
    def drawpixel(x,y,flush:bool=True):
        x,y = int(x),int(y)

        if 0 <= x < TermGL.width and 0 <= y < TermGL.height*2:
            TermGL.setpixel(x,y,TermGL.color_rgb)

            if TermGL.drawing: TermGL._drawpixel(x,y,flush=flush)
    
    @staticmethod
    def drawscreen():
        w,h,c = TermGL.pixels.shape
        for y in range(0,h,2):
            for x in range(w):
                r,g,b = TermGL.getpixel(x,y)
                if not (r == g == b == 0):
                    TermGL._drawpixel(x,y,flush=False)
        
        TermGL.flush()
    
    @staticmethod
    def _getlinepoints(x0,y0,x1,y1)->list(tuple):
        x0,y0,x1,y1 = int(x0), int(y0), int(x1), int(y1)

        if x0 > x1:
            t = x0
            x0 = x1
            x1 = t

            t = y0
            y0 = y1
            y1 = t
        
        # Bresenham
        dx = x1 - x0
        dy = y1 - y0

        points = []

        if dy > dx:
            x = x0
            D = 2*dx - dy
            for y in range(y0, y1+1):
                points.append((x,y))
                if D > 0:
                    x += 1
                    D += (2 * (dx - dy))
                else:
                    D += 2*dx
        else:
            y = y0
            D = 2*dy - dx
            for x in range(x0, x1+1):
                points.append((x,y))
                if D > 0:
                    y += 1
                    D += (2 * (dy - dx))
                else:
                    D += 2*dy
        
        return points
    
    @staticmethod
    def drawline(x0,y0,x1,y1,flush:bool=True):
        x0,y0,x1,y1 = int(x0), int(y0), int(x1), int(y1)
        
        if TermGL.ENABLE_ANTI_ALIASING:
            pass
        else:
            # Bresenham
            for x,y in TermGL._getlinepoints(x0,y0,x1,y1):
                TermGL.drawpixel(x,y, flush=False)
        
        if flush: TermGL.flush()
    
    @staticmethod
    def drawrect(x0,y0,x1,y1,flush:bool=True):
        x0,y0,x1,y1 = int(x0), int(y0), int(x1), int(y1)
        for y in range(y0,y1):
            for x in range(x0,x1):
                TermGL.drawpixel(x,y,flush=False)
        
        if flush: TermGL.flush()
    
    @staticmethod
    def drawtri(x0,y0,x1,y1,x2,y2,flush:bool=True):
        x0,y0,x1,y1,x2,y2 = int(x0), int(y0), int(x1), int(y1), int(x2), int(y2)

        points = TermGL._getlinepoints(x0,y0,x2,y2)
        # print(points)
        # 1/0

        for x,y in points:
            TermGL.drawline(x,y,x1,y1,flush=False)
        
        if flush: TermGL.flush()

    @staticmethod
    def draw3dcube(cx,cy,cz,l,fl, flush:bool=False):
        # v = lambda xo,yo,zo: (fl*((cx+(l/2*xo))/(cz+(l/2*-zo))), fl*((cy+(l/2*yo))/(cz+(l/2*-zo))))
        v = lambda xo,yo,zo: ((cx+(l/2*xo))*(fl/(cz+(l/2*-zo))), (cy+(l/2*yo))*(fl/(cz+(l/2*-zo))))
        # v = lambda xo,yo,zo: ((cx+(l/2*xo)), cy+(l/2*yo))
        # TermGL.drawtri(cx-l/2,cy-l/2,cx+l/2,cy+l/2,cx-l/2,cy+l/2)

        # print(*v(-1,1,-1),'.', *v(1,1,1),'.', *v(-1,1,1),'.')

        # Bottom face
        TermGL.setcolor(255,255,0)
        TermGL.drawtri(*v(-1,1,-1), *v(1,1,1), *v(-1,1,1), flush=False)
        TermGL.drawtri(*v(-1,1,-1), *v(1,1,-1), *v(1,1,1), flush=False)
        # Back face (not culling)
        TermGL.setcolor(0,255,0)
        TermGL.drawtri(*v(-1,-1,-1), *v(1,1,-1), *v(-1,1,-1), flush=False)
        TermGL.drawtri(*v(-1,-1,-1), *v(1,-1,-1), *v(1,1,-1), flush=False)
        # Right face
        TermGL.setcolor(255,0,255)
        TermGL.drawtri(*v(1,-1,-1), *v(1,1,1), *v(1,1,-1), flush=False)
        TermGL.drawtri(*v(1,-1,-1), *v(1,-1,1), *v(1,1,1), flush=False)
        # Left face
        TermGL.setcolor(0,0,255)
        TermGL.drawtri(*v(-1,-1,-1), *v(-1,1,1), *v(-1,1,-1), flush=False)
        TermGL.drawtri(*v(-1,-1,-1), *v(-1,-1,1), *v(-1,1,1), flush=False)
        # Front face
        TermGL.setcolor(255,0,0)
        TermGL.drawtri(*v(-1,-1, 1), *v(1,1,1), *v(-1,1,1), flush=False)
        TermGL.drawtri(*v(-1,-1, 1), *v(1,-1,1), *v(1,1,1), flush=False)
        # Top face
        TermGL.setcolor(255,255,0)
        TermGL.drawtri(*v(-1,-1,-1), *v(1,-1,1), *v(-1,-1,1), flush=False)
        TermGL.drawtri(*v(-1,-1,-1), *v(1,-1,-1), *v(1,-1,1), flush=False)

        if flush: TermGL.flush()


        # focal length * x/z, focal length * y/z

# TermGL.clearscreen()
# TermGL.setcolor(100,200,50)
# TermGL.drawpixel(50,3)
# TermGL.drawline(6,7,0,0)

# TermGL.drawrect(70,13,80,19)

# TermGL.drawscreen()