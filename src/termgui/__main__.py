from pathlib import Path
import os

from .parsecmd import parse
from .boot import boot
from .run import run, ProgramNotFoundError
from . import Utils, CLI, Console, Process, __version__, Env, Args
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
    home = Env.home
    cwd = Env.cwd
    til = Env.til
    out = Env.term

    out.show()
    out.focus()
    
    # prevent escape
    if not Path.cwd().is_relative_to(home):
        os.chdir(home)

    # Strip outside
    cwd = str(Path.cwd())[til:]
    cli.set('cwd', cwd)
    Env.cwd = cwd

    out.setprompt(f'~{cwd.replace('\\', '/')} $ ')

    # out.focus()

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

    Env.home = home
    Env.til = til
    Env.cwd = cwd
    Env.version = __version__

    cons = Console(cli, onsubmit=_run, prompt=f'~{cwd.replace('\\', '/')} $ ', tabcomplete=tabfn)
    cons.prompt.style.color = Color.BLUE
    cli.set('out', cons)
    Env.term = cons
    Env.terminal = Env.term

    cons.focus()

    cli.draw()
    cli.start()