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

log = Log(cli)
# log.pos(x=0,y=0,dir=UIStyle.TOPLEFT)
log.size(w=20, h=6)

# print(log.getx(), log.gety(), log.getw(), log.geth())
# # # # 
# 1/0

def sub(v:str):
    log.log(v)

# f = Frame(cli)
# f.size(w=10,h=5)
# f.pos(x=50, dir=UIStyle.BOTTOMRIGHT)
# str1 = String(f, value="Hello W")
# str1.pos(dir=UIStyle.TOPRIGHT)

txt = Textbox(cli, onsubmit=sub)
txt.size(w=cli.getw(), h=1)
txt.pos(dir=UIStyle.BOTTOMLEFT)

txt.focus()

cli.draw()

# def kphandle(key): print(key)

# cli.listento(CLI.EVENT_KEYPRESS, kphandle)

cli.start()