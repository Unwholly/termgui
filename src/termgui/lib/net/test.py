from scratchattach import Session
import requests
from PIL import Image
from PIL.PngImagePlugin import PngInfo
from pathlib import Path
from io import BytesIO
import scratchattach as sa

us = 'QyPzyOV4Ncza3KM9PuTu'
ps = 'gzNc=eEt-h4-?vyJer8*.qCver[PaZsxqi'
session = sa.login(us,ps)

addr = 1451564600

sourcesession = session
imgsession = requests.Session
source = sourcesession.connect_project(addr)
    
# def getimg(addr:int|str)->Image.Image:
#     imgurl = f'https://cd2.scratch.mit.edu/get_image/project/{addr}_480x360.png'
#     return Image.open(BytesIO(imgsession.get(imgurl).content)).convert('RGB')

def sendimg(im):
    # im.save(f'{addr}.png', 'PNG')
    try:
        source.set_thumbnail(file='output.png')
        # Path(f'{self.addr}.png').unlink(missing_ok=True)
    except requests.exceptions.JSONDecodeError:
        raise

def newimg(w,h):
    im = Image.new('RGB', (int(w),int(h)))

    meta = PngInfo()
    meta.add_text('test_data', 'abcdefghi')
    im.save('output.png', pnginfo=meta)

    i = Image.open('output.png')
    print(i.text)

    sendimg(im)

    i = Image.open('1451564600_480x360.png')
    print(i.text)

    # im.save(f'{addr}.png', 'PNG')

while True:
    w = int(input('w? '))
    h = int(input('h? '))

    newimg(w,h)

    print(source.thumbnail_url)
