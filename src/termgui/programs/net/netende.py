import math, random
from PIL import Image
import base64 as b64
from datetime import datetime, timezone, UTC
import struct
from .baseende import BaseEnde

class NetEnde(BaseEnde):
    SOH = '\x01'
    STX = '\x02'
    ETX = '\x03'
    EOT = '\x04'
    ACK = '\x06'
    SYN = '\x16'

    SEQMAX = (2**32)-1

    def __init__(self, im:Image.Image, chunksize:int) -> None:
        self.super().__init__(im)

        self.cz = chunksize

        self.VER = 0
        self.TYPESTR = 1
        self.TYPEFILE = 2

        self.seq = -1
        self.tseq = -1

    def handshake(self, target):
        self.settoffset(0)

        ## Packet header
        self.setbyte()

        ## Content header
        self.setbyte(self.SOH)
        self.setnum(5) # length of content

        ## Data
        self.setbyte(self.STX)

        self.setbyte(self.SYN)
        self.seq = random.randint(0, self.SEQMAX)
        self.setnum(self.seq, 4)

        self.setbyte(self.ETX)

        ## CRC/Checksum
        # self.setnum()
        self.setbyte(self.EOT)

        self.send()

        response = self.awaitresponse()

        

    def encheader(self, type, len:int, id:int, offset:int|None=None):
        self.setoffset(offset)
        self.setnum(self.VER)
        self.setnum(type)
        self.setnum(id, size=2)
        self.settimestamp(datetime.now(UTC).timestamp())
        self.setnum(len, size=2)

    def decheader(self, offset:int|None=None)->dict:
        self.setoffset(offset)
        v = self.getnum()
        match v:
            case 0:
                dt = self.getnum()
                id = self.getnum(2)
                tm = self.gettimestamp()
                sz = self.getnum(2)
                if dt == self.TYPESTR:
                    data = self.getstr(sz)
                else:
                    data = self.getbytes(sz)

                return {
                    'version': v,
                    'type': dt,
                    'id': id,
                    'timestamp': tm,
                    'length': sz,
                    'content': data
                }

        return {'version': v}

    def decstr(self, offset:int|None=None)->dict:
        self.setoffset(offset)
        r = self.decheader(offset)
        match r['version']:
            case 1:
                if not isinstance(r['conent'], str):
                    rawc = bytearray(r['content'])
                    r['content'] = rawc.decode()

        return r

    def encstr(self, data:str, id:int, offset:int|None=None):
        self.setoffset(offset)
        o1 = self.i
        size = len(data.encode())
        self.encheader(self.TYPESTR, size, id)
        o2 = self.i

        if size > self.cz - (o1 - o2):
            # cut off
            self.setstr(data[0:self.cz - (off - offset)])
        else:
            self.setstr(data)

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