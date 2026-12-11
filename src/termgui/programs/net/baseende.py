import math
from PIL import Image
import base64 as b64
from datetime import datetime, timezone, UTC
import struct
from typing import Literal

class BaseEnde:
    def __init__(self, im:Image.Image|str) -> None:
        if isinstance(im, str):
            # im = Image.open(im).convert('RGB')
            im = Image.open(im)
        
        # self.im = im.convert('RGB')
        self.im = im
        self.w, self.h = im.size
        self.map = im.load()

        self.i = 0
        self.bit = 0

    def getoffset(self)->int: return self.i
    def setoffset(self, i:int|None, b:int|None=0):
        if i is not None: self.i=i
        if b is not None: self.setbitoffset(b)
    def getbitoffset(self)->int: return self.bit
    def setbitoffset(self, b:int|None):
        if b is not None: self.bit = b
        if self.bit > 7: self.setoffset(self.i+1,self.bit-8)

    def getimg(self): return self.im

    def xyfrompxoffset(self, offset:int)->tuple[int,int]:
        # if offset >= (self.w-1)*(self.h-1): return (self.w-1,self.h-1)
        # raise Exception(self.w, self.h)
        if offset >= self.w*self.h: raise IndexError(f'Pixel offset out of bounds ({self.w}, {self.h})')
        return (offset%self.w, offset//self.w)

    def _setpx(self, xy:tuple[int,int]|list[int], value:float|tuple[int,...]):
        x,y=xy
        self.map[x,y]=value # type: ignore

    def _getpixelsflat(self, offset:int, size:int):
        r = []
        for i in range(size):
            px = self.im.getpixel(self.xyfrompxoffset(offset+i))
            for v in px: # type: ignore
                r.append(v)
            
        return r

    def getbytes(self, size:int=1, offset:int|None=None)->bytearray:
        if offset is None: offset = self.i
        self.setoffset(self.i+size)

        pxoff = math.floor(offset/3)
        pxsz = math.ceil(size/3)
        pxs = self._getpixelsflat(pxoff,pxsz+1)

        return bytearray(pxs[offset%3:offset%3+size])
    
    def getbyte(self, offset:int|None=None)->int: return self.getbytes(1, offset)[0]
    def setbyte(self, v:int, offset:int|None=None):
        if 0 <= v < 256: self.setbytes([v], offset)
        else: raise Exception(f'{v} is not a valid byte between the 0 and 255 (inclusive)!')
    
    def getbitflag(self, bit:int|None=None, offset:int|None=None)->bool:
        if bit is None: bit = self.bit
        b = self.getbyte(offset)
        self.setoffset(self.i-1) # move backward
        bisexuality = b & (1 << self.bit)
        self.setbitoffset(self.bit+1)
        self.setoffset(self.i-1)
        return bisexuality != 0
    def getbit(self, bit:int|None=None, offset:int|None=None)->Literal[1,0]:
        return int(self.getbitflag(bit,offset)) # type: ignore
    def setbit(self, v:bool|int, bit:int|None=None, offset:int|None=None):
        if bit is None: bit = self.bit
        b = self.getbyte(offset)
        self.setoffset(self.i-1) # move backward
        v = int(bool(v))
        if v:
            bisexualbyte = b | (int(bool(v)) << self.bit)
        else:
            bisexualbyte = b & ~(int(bool(v)) << self.bit)
        self.setbitoffset(self.bit+1)
        self.setbyte(bisexualbyte)
        self.setoffset(self.i-1)

    def getbits(self, size:int, bit:int|None=None, offset:int|None=None)->list[Literal[1,0]]:
        if bit is None: bit = self.bit
        bits = []
        for i in range(bit, bit+size):
            bits.append(self.getbit(bit, offset))
        return bits
    def setbits(self, bits:list|tuple[Literal[1,0]|bool], bit:int|None=None, offset:int|None=None):
        for b in bits:
            self.setbit(b, bit, offset)

    def getbool(self, offset:int|None=None)->bool: return self.getbyte(offset) != 0
    def setbool(self, v:bool, offset:int|None=None): self.setbyte(int(v), offset)

    def getbitnum(self, size:int=1, bit:int|None=None, offset:int|None=None)->int:
        bits = self.getbits(size, bit, offset)
        v = 0
        for i,b in enumerate(bits):
            v += 2**i * b
        return v

    def setbitnum(self, v:int, size:int=1, bit:int|None=None, offset:int|None=None)->int:
        if v >= 2**size: raise Exception('Value cannot fit within the specified number of bits!')
        bits = []
        for i in range(size,-1,-1):
            b = v//(2**i)
            bits.append(b)
            v -= b*(2**i)
        bits.reverse()
        self.setbits(bits, bit, offset)

    def getnum(self, size:int=1, offset:int|None=None, byteorder:Literal['big', 'little']='big')->int:
        return int.from_bytes(self.getbytes(size, offset), byteorder)
    def setnum(self, n:int, size:int=1, offset:int|None=None, byteorder:Literal['big', 'little']='big'):
        self.setbytes(n.to_bytes(size, byteorder=byteorder), offset)
    
    def getstr(self, size:int=1, offset:int|None=None)->str:
        raw = bytearray(self.getbytes(size,offset))
        txt = bytearray(raw).decode(encoding='utf-8')
        return txt
    def setstr(self, data:str, offset:int|None=None):
        self.setbytes(bytearray(data.encode()), offset)
    
    def getlenstr(self, offset:int|None=None)->str:
        size = self.getnum(2, offset)
        return self.getstr(size, offset)
    def setlenstr(self, data:str, offset:int|None=None):
        data = bytearray(data.encode())
        self.setnum(len(data), size=2)
        self.setbytes(data, offset)

    def gettimestamp(self, offset:int|None=None, size=8, byteorder:Literal['big', 'little']='big')->int:
        return self.getnum(size=size, offset=offset, byteorder=byteorder)
    def settimestamp(self, n:int|float, offset:int|None=None, size=8, byteorder:Literal['big', 'little']='big'):
        self.setnum(int(n), size=size, offset=offset, byteorder=byteorder)

    def getb64(self, size:int=1, offset:int|None=None)->bytes:
        return b64.b64decode(self.getstr(size,offset))

    def setbytes(self, data:list[int]|bytearray|bytes, offset:int|None=None):
        if offset is None: offset = self.i
        data = bytearray(data)
        size = len(data)
        self.i += size
        off3 = offset%3 # index in the (r, g, b)

        pxoff = math.floor(offset/3)
        pxsz = math.ceil(size/3)

        flatdata = self._getpixelsflat(pxoff, pxsz)

        off1 = offset%3

        end = size+off3

        flatdata[off1:end] = data

        # extend so tuples are three
        len3 = len(flatdata)%3
        if len3 != 0:
            new = self._getpixelsflat(pxoff+pxsz,1)
            for i in range(3-len3):
                flatdata.append(new[i])

        for i in range(0, len(flatdata), 3):
            px = flatdata[i:i+3]
            xy = self.xyfrompxoffset(pxoff+math.floor(i/3))
            self._setpx(xy, tuple(px))