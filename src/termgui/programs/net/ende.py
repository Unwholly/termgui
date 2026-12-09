import math
from PIL import Image
import base64 as b64
from datetime import datetime, timezone, UTC
import struct

class Ende:
    def __init__(self, im:Image.Image, chunksize:int) -> None:
        self.im = im
        self.w, self.h = im.size
        self.map = im.load()
        self.cz = chunksize

        self.VER = 0

        self.TYPESTR = 1
        self.TYPEFILE = 2

    def getimg(self): return self.im

    def xyfrompxoffset(self, offset:int, w=480, h=360)->tuple[int,int]:
        # if offset >= (self.w-1)*(self.h-1): return (self.w-1,self.h-1)
        if offset >= self.w*self.h: raise IndexError('Pixel offset out of bounds')
        return (offset%self.w, math.floor(offset/self.w))

    # def xyfrompxoffset(self, offset: int) -> tuple[int, int]:
    #     width, height = self.im.size

    #     if not 0 <= offset < width * height:
    #         raise IndexError("Pixel offset out of bounds")

    #     return offset % width, offset // width

    def _setpx(self, xy:tuple[int,int]|list[int], value:float|tuple[int,...]):
        x,y=xy
        # print(xy, value)
        # print(value)
        self.map[x,y]=value # type: ignore

    def _getpixelsflat(self, offset:int, size:int):
        r = []
        for i in range(size):
            px = self.im.getpixel(self.xyfrompxoffset(offset+i))
            for v in px: # type: ignore
                r.append(v)
            
        return r

    def getbytes(self, offset:int, size:int=1)->tuple[int]:
        pxoff = math.floor(offset/3)
        pxsz = math.ceil(size/3)
        pxs = self._getpixelsflat(pxoff,pxsz+1)

        # print(pxs, pxoff, pxsz, offset, size, pxs[offset%3:offset%3+size])

        return tuple(pxs[offset%3:offset%3+size])
    
    def getstr(self, offset:int, size:int=1)->str:
        raw = bytearray(self.getbytes(offset, size))
        txt = bytearray(raw).decode()
        return txt

    def getb64(self, offset:int, size:int=1)->bytes:
        return b64.b64decode(self.getstr(offset,size))

    def setbytes(self, offset:int, data:list[int]|bytearray):
        data = list(data)
        size = len(data)
        size1 = size-1
        off3 = offset%3 # index in the (r, g, b)
        eoff3 = [0,2,1][off3]

        pxoff = math.floor(offset/3)
        pxsz = math.ceil(size/3)

        flatdata = self._getpixelsflat(pxoff, pxsz)

        off1 = offset%3
        off2 = (size+offset)%3

        end = size+off3

        # print(flatdata)
        flatdata[off1:end] = data

        # extend so tuples are three
        len3 = len(flatdata)%3
        if len3 != 0:
            new = self._getpixelsflat(pxoff+pxsz,1)
            # print(new)
            for i in range(3-len3):
                flatdata.append(new[i])
        # n = 0
        # for i in range(off1,end):
        #     flatdata[i] = data[n]
        #     n += 1
        
        # print(flatdata, data, offset, pxoff, size, pxsz)

        for i in range(0, len(flatdata), 3):
            px = flatdata[i:i+3]
            xy = self.xyfrompxoffset(pxoff+math.floor(i/3))
            # print(flatdata, px, data)
            self._setpx(xy, tuple(px))

    def setstr(self, offset:int, data:str):
        self.setbytes(offset, bytearray(data.encode()))

    def encheader(self, offset:int, type, len:int, id:int)->int:
        self.setbytes(offset, [self.VER]) # version
        self.setbytes(offset+1, [type]) # data type
        self.setbytes(offset+2, bytearray(id.to_bytes(2, 'big'))) # id
        self.setbytes(offset+4, bytearray(math.floor(datetime.now(UTC).timestamp()).to_bytes(8, 'big'))) # timestamp (UTC)
        self.setbytes(offset+12, bytearray(len.to_bytes(2, 'big'))) # len

        return offset+14

    def decheader(self, offset:int)->dict:
        v = self.getbytes(offset, 1)[0]
        match v:
            case 0:
                dt = struct.unpack('>B', bytes(self.getbytes(offset+1, 1)))[0]
                id = struct.unpack('>H', bytes(self.getbytes(offset+2, 2)))[0]
                tm = struct.unpack('>Q', bytes(self.getbytes(offset+4, 8)))[0]
                sz = struct.unpack('>H', bytes(self.getbytes(offset+12, 2)))[0]
                data = self.getbytes(offset+14, sz)

                return {
                    'version': v,
                    'type': dt,
                    'id': id,
                    'timestamp': tm,
                    'length': sz,
                    'content': data
                }

        return {'version': v}

    def decstr(self, offset:int)->dict:
        r = self.decheader(offset)
        match r['version']:
            case 1:
                rawc = bytearray(r['content'])
                r['content'] = rawc.decode()

        return r

    def encstr(self, offset:int, data:str, id:int):
        size = len(data.encode())
        off = self.encheader(offset, self.TYPESTR, size, id)
        if size > self.cz - (off - offset):
            self.setstr(off, data[0:self.cz - (off - offset)]) # the data
        else:
            self.setstr(off, data)

    def setslotsize(self,size:int): self.slotsize = size
    def setnumslots(self,n:int): self.numslots = n

    def getslotcode(self,slot:int)->int:
        return self.getbytes(slot*self.slotsize,1)[0]
    def getslotname(self,slot:int)->str:
        return self.getstr(slot*self.slotsize+2,self.getbytes(slot*self.slotsize+1)[0])

    def getslot(self, slot:int)->tuple[int,str]:
        code = self.getslotcode(slot)
        value = self.getslotname(slot)
        return (code,value)

    def setslotcode(self, slot:int, code:int):
        self.setbytes(slot*self.slotsize, [code])
    def setslotname(self, slot:int, name):
        self.setbytes(slot*self.slotsize+1, [len(name.replace('\x00',''))])
        self.setstr((slot*self.slotsize)+2, name)
        
    def setslot(self, slot:int,code:int,name):
        self.setslotcode(slot,code)
        self.setslotname(slot,name)

    def setslottimer(self, slot:int,v:int):
        # print((self.slotsize*self.numslots)+(slot*2), bytearray(v.to_bytes(2, 'big')), v, 'bytes, v')
        self.setbytes((self.slotsize*self.numslots)+(slot*2),bytearray(v.to_bytes(2, 'big')))
    def getslottimer(self, slot:int)->int:
        # print(bytes(self.getbytes((self.slotsize*self.numslots)+(slot*2))), struct.unpack('>H', bytes(self.getbytes((self.slotsize*self.numslots)+(slot*2), 2)))[0], 'bytes, int')
        return struct.unpack('>H', bytes(self.getbytes((self.slotsize*self.numslots)+(slot*2), 2)))[0]
