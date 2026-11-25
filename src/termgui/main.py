from objs.cli import CLI
from objs.textbox import Textbox
from objs.string import String
from objs.log import Log
from objs.frame import Frame
from objs.uistyle import UIStyle

from objs.utils import Utils as u

u.clrscreen()

username = 'Jan'

cli = CLI()
f = Frame(cli)
f.size(w=10,h=5)
f.pos(x=50, dir=UIStyle.BOTTOMRIGHT)
str1 = String(f, value="Hello W")
str1.pos(dir=UIStyle.TOPRIGHT)

cli.draw()