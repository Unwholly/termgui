import scratchattach as sa
from PIL import Image
import requests
from io import BytesIO
from .ende import Ende
import warnings

class ImgInterface:
    def __init__(self, p_id: int,login:list[str]|tuple[str,str], defaultchunksize:int=32, slotsize:int=-1, log:bool=True,maxslots:int=-1) -> None:
        warnings.filterwarnings('ignore', category=sa.LoginDataWarning)
        self.s = requests.Session()
        self.p_id = p_id
        if log: print('Logging in...')
        self.sesh = sa.login(*login)
        if log: print('Connecting to server...')
        self.pj = self.sesh.connect_project(self.p_id)
        self.defaultchunksize = 2048
        self.slotsize = slotsize
        self.maxslots = maxslots

        if log: print('Retrieving Data...')
        self.e = Ende(self.retrieveimg(self.p_id), self.defaultchunksize)
        self.e.setslotsize(self.slotsize)
        self.e.setnumslots(self.maxslots)

        self.otherendes = [] # ???

    # reload *self* image
    def reloadimg(self):
        self.e = Ende(self.retrieveimg(self.p_id), self.defaultchunksize)
        self.e.setslotsize(self.slotsize)
        self.e.setnumslots(self.maxslots)

    # get any image
    def retrieveimg(self, p_id:int)->Image.Image:
        imgurl = f'https://uploads.scratch.mit.edu/get_image/project/{p_id}_480x360.png'

        return Image.open(BytesIO(self.s.get(imgurl).content))

    # send our image out
    def sendimg(self,r:int=0):
        self.e.getimg().save('img/output.png')
        try:
            self.pj.set_thumbnail(file='img/output.png')
        except requests.exceptions.JSONDecodeError:
            print('faileee')
            if r < 1:
                self.sendimg(r+1)

    def getende(self): return self.e