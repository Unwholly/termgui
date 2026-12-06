from termgui.objs import Utils, CLI, Textarea, String, UIStyle, LineNumbers
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import os

def main(args:list[str], cli):
    file = Path.cwd()
    arg = ''
    if len(args) > 0:
        for a in args:
            if not a.startswith('-'):
                arg = a
                file = file/arg

    if file.is_file():
        Utils.clrscreen()
        cli.get('out').hide()

        path = str(file)
        lines = []

        with open(path,'r') as f:
            data = f.read()
            lines = data.splitlines()
            f.close()
            # 1/0
        
        if len(lines) == 0: lines = ['']

        header = String(cli, value=Path(path).name)
        header.pos(x=5,y=0)
        header.style.underline = True
        header.style.dim = True

        editor = Textarea(cli)
        linenums = LineNumbers(cli, attach=editor)
        editor.oninput = linenums._follow
        # editor = Textarea(cli)
        editor.pos(x=5,y=1)
        editor.size(w=cli.getw()-5,h=cli.geth()-1)
        editor.loadlines(lines)

        linenums.pos(y=1)
        linenums.size(w=5,h=cli.geth()-1)
        linenums.style.dim = True

        editor.focus()

        cli.draw()
        # cli.start()
    else:
        cli.get('out').error(f'\'{arg}\' is not a file!')
