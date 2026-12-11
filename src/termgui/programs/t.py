from termgui import Env, Textbox, UIStyle, CLI, Utils
from termgui.runutils import RequiresProcess
import readchar as rc

ARGS = []

def main(args):
    cli = CLI.getcli()
    RequiresProcess(cli)

    Utils.clrscreen()

    inp = Textbox(cli)
    inp.size(w=cli.getw(), h=1)
    inp.pos(dir=UIStyle.BOTTOMRIGHT)

    inp.focus()
    cli.draw()

    def ex():
        # inp.unlisten()
        # screen.hide()

        # Utils.clrscreen()
        cli.exit()
    
    inp.bind(rc.key.CTRL_X, ex)