from objs.cli import CLI
from objs.textbox import Textbox
from objs.string import String
from objs.log import Log
from objs.frame import Frame
from objs.uistyle import UIStyle
from objs.navopt import Navopt
from objs.dropdown import Dropdown
from objs.textarea import Textarea

from objs.utils import Utils as u

import os
from pathlib import Path

from datetime import date, datetime

from ansicli import Color, BgColor

import ast

u.clrscreen()
cli = CLI()

path = 'src/termgui/boot.py'
lines = []

with open(path,'r') as f:
    data = f.read()
    lines = data.splitlines()
    f.close()

# tree = ast.parse(data)
# body = tree.body
# print(tree)
# print(body)
# print(body[0], type(body[0]).__mro__)

# for node in ast.walk(tree):
#     print(node)

editor = Textarea(cli)
editor.pos(x=5,y=1)
editor.size(w=cli.getw()-5,h=cli.geth()-1)
editor.loadlines(lines)

editor.focus()

cli.draw()
cli.start()