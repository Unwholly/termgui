from termgui import lib
from pathlib import Path
import os, sys
from ansicli import Color
from termgui import __version__

# boot = lib('boot').boot
parse = lib('parsecmd').parse
run = lib('run').run
ProgramNotFoundError = lib('run').ProgramNotFoundError
Utils = lib('ui/utils').Utils
CLI = lib('ui/cli').CLI
Console = lib('ui/console').Console
Process = lib('ui/process').Process
Env = lib('env').Env
RU = lib('runutils')
exceptions = lib('exceptions')

def _init(root:str):
    Env.ROOT = str(root)
    Env.CWD = '/'
    Env.HOME = '/root'
    Env.PATH = '/usr/local/bin:/usr/bin:/bin'

    try:
        Env.loadfromfile(RU.pathabs('~/.profile'))
    except FileNotFoundError:
        with open(RU.pathabs('~/.profile'), 'w') as f: f.close()
    
        Env.HOME = '/root'
        Env.CWD = '/root'
        Env.PATH = '/usr/local/bin:/usr/bin:/bin'
        Env.XDG_DATA_HOME = '~/.local/share'
        Env.XDG_CONFIG_HOME = '~/.config'
    
        Env.export(RU.pathabs('~/.profile'), 'HOME')
        Env.export(RU.pathabs('~/.profile'), 'CWD')
        Env.export(RU.pathabs('~/.profile'), 'PATH')
        Env.export(RU.pathabs('~/.profile'), 'XDG_DATA_HOME')
        Env.export(RU.pathabs('~/.profile'), 'XDG_CONFIG_HOME')

    RU.setcwd(Env.HOME)

def main():
    # boot()
    _init(str(Path.cwd()))

    Utils.clrscreen()
    cli = CLI()
    # Env.VERSION = __version__
    # Env.VERSION = __version__

    tabfn = lib('_utils/tabfn').tabfn

    cons = Console(cli, onsubmit=_run, prompt=f'{RU.pathstr('.')} $ ', tabcomplete=tabfn)
    cons.prompt.style.color = Color.BLUE
    Env.shell = cons
    Env.terminal = Env.shell # temporary, for compatibility

    cons.focus()

    cli.draw()
    cli.start()

def _run(e):
    # inp = input(f'~{cwd.replace('\\', '/')} $ ')
    parsed = parse(e.value)
    cmd = parsed[0]
    args = parsed[1]

    cli = e.object.getroot()

    P = Process(onexit=_done)
    P.start()
    try:
        run(cmd, args)
    except exceptions.RequiresNetException:
        P.stop('Please create an account with `net signup`, or login with `net login`.', Env.shell.error)
        # Env.shell.log(f'{Color.RED}Please create an account with `net signup`, or login with `net login`.{Color.DEFAULT}')
    except exceptions.InvalidNetCredentialsException:
        # P.stop()
        P.stop('Invalid net login credentials.', Env.shell.error)
        # Env.shell.log(f'{Color.RED}Invalid net login credentials.{Color.DEFAULT}')
    except ProgramNotFoundError as ex:
        # P.stop()
        P.stop(ex, Env.shell.error)
        # Env.shell.error(f'{ex}')
    except Exception as ex:
        if '--no-catch' in sys.argv: raise ex
        P.stop(ex, Env.shell.error)
        # Env.shell.error(f'{ex}')

def _done(*args):
    if len(args) >= 2:
        output = args[0]
        func = args[1]
    else:
        output = None
        func = None

    cli = CLI.getcli()
    out = Env.terminal

    out.show()
    out.focus()
    
    # prevent escape
    if not Path.cwd().is_relative_to(Env.ROOT):
        os.chdir(Env.ROOT)

    out.setprompt(f'{RU.pathstr('.')} $ ')

    # breakpoint()

    if output is not None and func is not None: func(output)

    # breakpoint()

    # out.focus()