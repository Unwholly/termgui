import ansicli as ac
from objs.utils import Utils as u
import ui
from ansicli import Color
import shutil

# u.ssw(f'{ac.Color.RED}{ac.BgColor.GREEN}Hello!{' '*5}{ac.Cursor.right(5)}a{ac.SGR.RESET}')

u.clrscreen()

ts = shutil.get_terminal_size()
#ts.fire

# win = ui.Div(0,0,ts.columns,ts.lines)

#TODO later ... stuff like Pos.BOTTOM or wtvr.. yk

screencli = ui.Screen()

p = ui.String(0,-1,'yuh >')
t = ui.Textbox(7, -1, -1, textcolor=Color.WHITE,bgcolor=Color.BLACK)
l = ui.Log(0,-2,-1,-1)

def test(v:str):
    l.addvalue(v)
    refresh()

def refresh():
    screencli.draw()

t.onsubmit(test)

screencli.addchildren(p,t,l)

hw = ui.String(0,0,'HellOwOrld!')
screendiag = ui.Screen(hw)

is_diag = False

def togdiag():
    if screendiag.isactive():
        screencli.setactive()
        t.unpause()
        u.clrscreen()
        screencli.draw()
    elif screencli.isactive():
        screendiag.setactive()
        t.pause()
        u.clrscreen()
        screendiag.draw()

cmdeye = ui.CmdEye('<alt>+d')
cmdeye.bind(togdiag)

p.draw()
t.draw()

t.focus()


t.f = test

while True:pass