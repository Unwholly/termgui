from termgui.objs import Utils, CLI, Textarea, String, UIStyle, LineNumbers, ObjectCollection, ObjectGrid
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess

def main(args:list[str], cli):
    RequiresProcess(cli)

    file = Path.cwd()
    arg = ''
    if len(args) > 0:
        for a in args:
            if not a.startswith('-'):
                arg = a
                file = file/arg

    if file.is_file():
        Utils.clrscreen()      

        # for easy deletion and grouping
        edit = ObjectCollection(cli)
        edit.size(w=cli.getw(), h=cli.geth())

        path = str(file)
        lines = []

        with open(path,'r') as f:
            data = f.read()
            lines = data.splitlines()
            f.close()
        
        if len(lines) == 0: lines = ['']

        header = String(edit, value=Path(path).name+' ')
        header.pos(x=5,y=0)
        header.style.underline = True
        header.style.dim = True

        editor = Textarea(edit)
        linenums = LineNumbers(edit, attach=editor)

        def oninp(e):
            header.value = Path(path).name + '*'
            header.draw()
            header.style.italic = True
            linenums._follow(e)

        editor.oninput = oninp
        editor.pos(x=5,y=1)
        editor.size(w=cli.getw()-5,h=cli.geth()-2)
        editor.loadlines(lines)

        linenums.pos(y=1)
        linenums.size(w=5,h=cli.geth()-2)
        linenums.style.dim = True
        
        cmds = {
            '^X': 'Exit',
            '^S': 'Save',
        }

        grid = ObjectGrid(edit)
        grid.pos(x=5, y=0, dir=UIStyle.BOTTOMLEFT)
        grid.size(w=cli.getw()-grid.getx(), h=1)
        grid.style.gap = 1

        for cmd, hint in cmds.items():
            String(grid, value=cmd, style=UIStyle(invert=True))
            String(grid, value=hint)
        
        def exit():
            # breakpoint()
            nonlocal edit
            nonlocal editor

            header.hide()
            
            editor.unlisten()
            # edit.hide()
            edit.remove()
            editor.hide()

            Utils.clrscreen()
            # cli.draw()
            cli.exit()
            # breakpoint()
        
        def save():
            header.value = Path(path).name + ' '
            header.style.italic = False
            header.draw()
            lines = editor.lines
            with open(Path(path), 'w') as f:
                f.write('\n'.join(lines))
                f.close()

        editor.bind(rc.key.CTRL_X, exit)
        editor.bind(rc.key.CTRL_S, save)

        editor.focus()

        cli.draw()
        
    else:
        cli.get('out').error(f'\'{arg}\' is not a file!')