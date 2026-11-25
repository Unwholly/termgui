from objs.cli import CLI
from objs.textbox import Textbox
from objs.string import String
from objs.log import Log
from objs.frame import Frame
from objs.uistyle import UIStyle
from objs.navopt import Navopt

from objs.utils import Utils as u

u.clrscreen()
cli = CLI()

def sub(v):
    opt.hide()
    s = String(cli, value=v)
    s.pos(dir=UIStyle.BOTTOMLEFT)

    s.draw()

    # opt.focus()

opt = Navopt(cli, onsubmit=sub)
opt.size(w=20, h=3)

o1 = String(opt, value="Option 1")
o2 = String(opt, value="Option 2")
o3 = String(opt, value="Option 3")
o4 = String(opt, value="Option 4")
o5 = String(opt, value="Option 5")
o6 = String(opt, value="Option 6")

opt.focus()


cli.draw()
cli.start()