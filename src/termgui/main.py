from objs.cli import CLI
from objs.textbox import Textbox
from objs.string import String
from objs.log import Log
from objs.frame import Frame
from objs.uistyle import UIStyle
from objs.navopt import Navopt
from objs.dropdown import Dropdown

from objs.utils import Utils as u

u.clrscreen()
cli = CLI()

# def sub(v):
#     # opt.hide()
#     s = String(cli, value=v)
#     s.pos(dir=UIStyle.BOTTOMLEFT)

#     s.draw()

#     s.remove()

#     opt.focus()

# opt = Navopt(
#     parent=cli,
#     onsubmit=sub,
#     options=[
#         "Option 1",
#         "Option 2",
#         "Option 3",
#         "Option 4",
#         "Option 5",
#         "Option 6"
#     ]
# )
# opt.size(w=20, h=3)

# opt.focus()

dr = Dropdown(
    parent=cli,
    options=[
        "Option 1",
        "Option 2",
        "Option 3",
        "Option 4",
    ]
)
dr.size(w=20)
dr.opt.size(w=20,h=3)

dr.focus()

# print(dr.listeners)
# 1/0

cli.draw()
cli.start()
# print(cli.isfocused(dr))
# print(cli.isfocused(dr.opt))
# 1/0