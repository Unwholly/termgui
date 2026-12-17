from termgui import lib
# from .exceptions import *
from pathlib import Path
import os
from functools import wraps

Process = lib('ui/process').Process
Env = lib('env').Env

terminal = None

class ProgramClosedException(Exception):
    """Used to exit the program. Duct-tape solution?"""
    pass

class RequiresProcessException(Exception):
    """For stuff"""
    pass
class RequiresNetException(Exception):
    """When the user is not logged in to the net but attempts to send data."""
    pass
class InvalidNetCredentialsException(Exception):
    pass
class RequiresWaitException(Exception): pass

def pathres(path):
    p = Path(path).as_posix()
    if p.startswith('/'): p = Path(f'{Env.ROOT}/{p[1:]}').resolve()
    elif p.startswith('~'): p = Path(f'{Env.ROOT}/{Env.HOME}/{p[1:]}').resolve()
    elif p.startswith('./'): p = Path(f'{Env.ROOT}/{Env.CWD}/{p[2:]}')
    elif p == '.': p = Path(f'{Env.ROOT}/{Env.CWD}')
    else: p = Path(f'{Env.ROOT}/{Env.CWD}/{Path(p).as_posix()}').resolve()

    if not p.is_relative_to(Env.ROOT): p = Path(Env.ROOT).resolve()

    return p

def pathabs(path): return pathres(path)
def pathrel(path): return Path(f'/{pathres(path).relative_to(Env.ROOT)}')
def pathstr(path):
    p = pathrel(path)
    home = Env.HOME
    root = Env.ROOT
    p = pathrel(path)
    if p.is_relative_to(home):
        rel = p.relative_to(home)
        if rel == '.': rel = ''
        p = Path(f'~/{rel}')
    elif p.is_relative_to(root):
        rel = p.relative_to(root)
        if rel == '.': rel = ''
        p = Path(f'/{rel}')
    
    # return str(p).replace('\\', '/')
    # breakpoint()
    return p.as_posix()

def getcwd(): return pathabs(Env.CWD)
def getroot(): return Path(Env.ROOT)
def gethome(): return pathabs(Env.HOME)

def setroot(path): Env.ROOT = Path(path).as_posix()
def setcwd(path):
    Env.CWD = pathrel(path).as_posix()
    # breakpoint()

def echo(v): Env.terminal.echo(v)
def echolines(v): Env.terminal.echolines(v)
def error(v): Env.terminal.error(v)
    
class RequiresProcess():
    def __init__(self, p):
        if not isinstance(p, Process):
            raise RequiresProcessException

class RequiresNet():
    def __init__(self, p, user, us):
        if user.strip() == '' or user not in us or len(us) == 0:            
            raise RequiresNetException

class RequiresWait():
    def __init__(self, p):
        try:
            if p.done is None:
                raise RequiresWaitException
        except AttributeError:
            raise RequiresWaitException