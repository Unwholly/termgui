from scratchattach import Session
import requests
from PIL import Image
from pathlib import Path
from io import BytesIO
from threading import Thread
import time
from termgui import lib

baseende = lib('net/baseende')
BaseEnde = baseende.BaseEnde

class NetConn:
    def __init__(self, addr:int|str, target:int|str, session:Session):
        # warnings.filterwarnings('ignore', category=sa.LoginDataWarning)
        self.addr = int(addr)
        self.target = int(target)
        self.sourcesession = session
        self.imgsession = requests.Session()

        self.source = self.sourcesession.connect_project(self.addr)

        self.ende = BaseEnde(self.getimg(self.addr))

        self.saddress = 0 # 32-bit
        self.daddress = int(self.target) # 32-bit
        self.tcplength = 0 # 16-bit, measure of the combined length, in bytes, of the below fields (including data)

        self.sport = 0 # 16-bit
        self.dport = 0 # 16-bit

        self.seqnum = 1 # 32-bit sequence number
        self.acknum = 0 # 32-bit acknowledgement number (when ACK is set)

        self.doffset = 0 # 4-bit size (*16 bits) of TCP header. Currently always 7 (112 bits, 14 bytes)
        self.rsrvd = 0 # 4 bits, should always be 0, and ignored.

        # flags
        self.ACK = 0
        self.SYN = 0
        self.RST = 0
        self.FIN = 0
        # other 4 flags are set to 0

        # self.checksum = 0 # 16-bit

        self.data = []

        # self.seq = DataField(0, DataType.num(4))

        self.polls = {}
    
    def establish(self, dstaddr:str|int, dstport=None):
        pass

    def setseqnum(self, n:int):
        self.ende.setnum(n, size=4, offset=0)

    def incseqnum(self, n:int=1):
        self.setseqnum(self.getseqnum()+1)

    def getseqnum(self)->int:
        return self.ende.getnum(size=4, offset=0)

    def addpoll(self, intervalms: int, reciever)->Thread:
        self.acknum = BaseEnde(self.getimg(self.target)).getnum(4,0)
        self.setseqnum(self.getseqnum()+1)
        def poller():
            # while not event.wait(intervalms/1000):
            lastupdate = time.time()
            while reciever in self.polls:
                if  time.time() - lastupdate > intervalms/1000:
                    e = BaseEnde(self.getimg(self.target))
                    e.setoffset(0)
                    seq = e.getnum(4)
                    # if seq == self.acknum:
                    lastupdate = time.time()
                    if seq > self.acknum:
                        self.acknum = seq
                        content = e.getlenstr()
                        # breakpoint()
                        reciever(self.target, content)
                        # try:
                        # except IndexError:
                        #     pass

        thread = Thread(target=poller)
        if reciever in self.polls: pass # error?
        self.polls[reciever] = thread
        return thread

    def removepoll(self, receiver):
        del self.polls[receiver]

    def sendplain(self, data:str):
        self.ende.setoffset(0)
        self.setseqnum(self.seqnum)
        self.ende.setlenstr(data)
        # breakpoint()
        self.sendimg()
        self.seqnum += 1
    
    def getimg(self, addr:int|str)->Image.Image:
        imgurl = f'https://uploads.scratch.mit.edu/get_image/project/{addr}_480x360.png'
        return Image.open(BytesIO(self.imgsession.get(imgurl).content)).convert('RGB')
    
    def sendimg(self):
        self.ende.im.save(f'{self.addr}.png')
        try:
            self.source.set_thumbnail(file=f'{self.addr}.png')
            # Path(f'{self.addr}.png').unlink(missing_ok=True)
        except requests.exceptions.JSONDecodeError:
            raise
            pass