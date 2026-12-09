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