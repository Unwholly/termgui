from objs.cli import CLI
from objs.textbox import Textbox
from objs.string import String
from objs.log import Log
from objs.frame import Frame
from objs.uistyle import UIStyle
from objs.navopt import Navopt
from objs.dropdown import Dropdown

from objs.utils import Utils as u

import os
from pathlib import Path

from datetime import date, datetime

from ansicli import Color, BgColor

# 1/0

u.clrscreen()
cli = CLI()

cli.set('path', '.')

def test(v):
    p = v.split(' ')[0]
    cli.set('path', str(Path(f'{cli.get('path')}/{p}')))
    pth = Path(cli.get('path'))
    if pth.is_dir():
        # idk.path = str(pth)
        nav.erase()
        # nav.options = []
        # for c in nav.getchildren():
        #     c.remove()
        nav.removeallchildren()
        # nav.idcounter = -1
        # nav.scroll = 0
        # nav.i = 0
        getlist(str(pth))
        nav.focus()
        nav.draw()

name = String(cli, value='Name',style=UIStyle(color=Color.CYAN))
name.pos(x=0,y=0)

size = String(cli, value='Size',style=UIStyle(color=Color.CYAN))
size.pos(x=31)

modif = String(cli, value='Modified',style=UIStyle(color=Color.CYAN))
modif.pos(x=53)

nav = Navopt(cli, onsubmit=test)
nav.size(w=69,h=cli.geth()-3)
nav.pos(y=1)

# nav.addopt('.')

def getlist(path):
    nav.addopt('..')
    with os.scandir(path) as dir:
        for i in dir:
            if i.is_file():
                st = i.stat()
                mtime = datetime.fromtimestamp(st.st_mtime)
                nav.addopt(f'{i.name.ljust(30,' ')} {f'{st.st_size} bytes'.ljust(16,' ')}      {date.strftime(mtime, '%Y-%m-%d %H:%M')}')
            elif i.is_dir():
                nav.addopt(f'{i.name.ljust(30,' ')}')

getlist('.')

nav.focus()
nav.draw()

cli.draw()
cli.start()