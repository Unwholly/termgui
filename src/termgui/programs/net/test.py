import scratchattach as sa
import requests
from PIL import Image
from pathlib import Path
from io import BytesIO
import os

us = 'QyPzyOV4Ncza3KM9PuTu'
ps = 'gzNc=eEt-h4-?vyJer8*.qCver[PaZsxqi'
addr = 1449728454
session = sa.login(us,ps)
source = session.connect_project(addr)

os.chdir('src/termgui/programs/net')
source.set_thumbnail(file='untitled.png')