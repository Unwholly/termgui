from pathlib import Path
import os

from .parsecmd import parse
from .boot import boot
from .run import run, ProgramNotFoundError
from . import Utils, CLI, Console, Process, __version__, Env, RU
from .exceptions import *
from ansicli import Color
from .programs._utils.tabfn import tabfn

def _run(e):
    # inp = input(f'~{cwd.replace('\\', '/')} $ ')
    parsed = parse(e.value)
    cmd = parsed[0]
    args = parsed[1]

    cli = e.object.getroot()
    
    try:
        cli.done = None
        run(cmd, args, cli)
        _done()
    except RequiresWaitException:
        cli.done = _done
        run(cmd, args, cli)
    except RequiresProcessException:
        # Env.terminal.hide()
        P = Process(onexit=_done)
        # P.set('home', Env.home)
        # P.set('cwd', Env.cwd)
        P.start()
        run(cmd, args, P)
    except RequiresNetException:
        log.log(f'{Color.RED}Please create an account with `net signup`, or login with `net login`.{Color.DEFAULT}')
    except InvalidNetCredentialsException:
        log.log(f'{Color.RED}Invalid net login credentials.{Color.DEFAULT}')
    except ProgramNotFoundError as ex:
        Env.term.error(f'{ex}')
    # except Exception as ex:
    #     # raise e
    #     cli.get('out').error(f'{ex}')

def _done():
    cli = CLI.getcli()
    out = Env.terminal

    out.show()
    out.focus()
    
    # prevent escape
    if not Path.cwd().is_relative_to(Env.ROOT):
        os.chdir(Env.ROOT)

    out.setprompt(f'{RU.pathstr('.')} $ ')

    # out.focus()

if __name__ == '__main__':
    boot()

    Utils.clrscreen()
    cli = CLI()
    Env.VERSION = __version__

    cons = Console(cli, onsubmit=_run, prompt=f'{RU.pathstr('.')} $ ', tabcomplete=tabfn)
    cons.prompt.style.color = Color.BLUE
    Env.term = cons
    Env.terminal = Env.term
    RU.terminal = Env.terminal

    cons.focus()

    cli.draw()
    cli.start()