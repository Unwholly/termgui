from pathlib import Path
import os

from .parsecmd import parse
from .boot import boot
from .run import run
from . import Utils, CLI, Console, Process, RequiresProcessException, __version__
from ansicli import Color

def _run(e):
    # inp = input(f'~{cwd.replace('\\', '/')} $ ')
    parsed = parse(e.value)
    cmd = parsed[0]
    args = parsed[1]

    cli = e.object.getroot()
    
    try:
        run(cmd, args, cli)
        _done()
    except RequiresProcessException:
        cli.get('out').hide()
        run(cmd, args, Process(onexit=_done))
    except Exception as ex:
        # raise e
        cli.get('out').error(f'{ex}')

def _done():
    cli = CLI.getcli()
    home = cli.get('home')
    cwd = cli.get('cwd')
    til = cli.get('til')

    cli.get('out').show()
    cli.get('out').focus()
    
    # prevent escape
    if not Path.cwd().is_relative_to(home):
        os.chdir(home)

    # Strip outside
    cwd = str(Path.cwd())[til:]
    cli.set('cwd', cwd)

    cli.get('out').setprompt(f'~{cwd.replace('\\', '/')} $ ')

if __name__ == '__main__':
    boot()
    home = str(Path.cwd())
    til = len(str(home))
    cwd = home[til:]

    Utils.clrscreen()
    cli = CLI()
    cli.set('home', home)
    cli.set('til', til)
    cli.set('cwd', cwd)
    cli.set('version', __version__)

    cons = Console(cli, onsubmit=_run, prompt=f'~{cwd.replace('\\', '/')} $ ')
    cons.prompt.style.color = Color.BLUE
    cli.set('out', cons)

    cons.focus()

    cli.draw()
    cli.start()

    # env = {
    #     'home': home,
    #     'cwd': cwd,
    #     'cli': cli
    # }

    # while True:
    #     inp = input(f'~{cwd.replace('\\', '/')} $ ')
    #     parsed = parse(inp)
    #     cmd = parsed[0]
    #     args = parsed[1]
        
    #     try:
    #         run(cmd, args, env)
    #     except Exception as e:
    #         # raise e
    #         print(f'ERROR: {e}')
        
    #     # if Path.cwd() != home: os.chdir(home)

    #     # prevent escape
    #     if not Path.cwd().is_relative_to(home):
    #         os.chdir(home)

    #     cwd = str(Path.cwd())[til:]

    #     env['cwd'] = cwd