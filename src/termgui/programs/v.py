from termgui import Env, Textbox, UIStyle, CLI, Utils, String
from termgui.runutils import RequiresProcess
import readchar as rc

ARGS = []

def main(args):
    cli = CLI.getcli()
    RequiresProcess(cli)

    Utils.clrscreen()

    a = String(cli, value='abcd')

    # inp.focus()
    # cli.draw()

    def ex():
        # inp.unlisten()
        # screen.hide()

        # Utils.clrscreen()
        cli.exit()
    
    # inp.bind(rc.key.CTRL_X, ex)