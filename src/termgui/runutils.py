from . import Process, Env
from .exceptions import *
from pathlib import Path
import os
from functools import wraps

class RU:
    terminal = None

    def pathres(path):
        p = Path(path).as_posix()
        if p.startswith('/'): p = Path(f'{Env.ROOT}/{p[1:]}').resolve()
        elif p.startswith('~'): p = Path(f'{Env.ROOT}/{Env.HOME}/{p[1:]}').resolve()
        elif p.startswith('./'): p = Path(f'{Env.ROOT}/{Env.CWD}/{p[2:]}')
        elif p == '.': p = Path(f'{Env.ROOT}/{Env.CWD}')
        else: p = Path(f'{Env.ROOT}/{Env.CWD}/{Path(p).as_posix()}').resolve()

        if not p.is_relative_to(Env.ROOT): p = Path(Env.ROOT).resolve()

        return p
    
    def pathabs(path): return RU.pathres(path)
    def pathrel(path): return Path(f'/{RU.pathres(path).relative_to(Env.ROOT)}')
    def pathstr(path):
        p = RU.pathrel(path)
        home = Env.HOME
        root = Env.ROOT
        p = RU.pathrel(path)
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

    def getcwd(): return RU.pathabs(Env.CWD)
    def getroot(): return Path(Env.ROOT)
    def gethome(): return RU.pathabs(Env.HOME)

    def setroot(path): Env.ROOT = Path(path).as_posix()
    def setcwd(path):
        Env.CWD = RU.pathrel(path).as_posix()
        # breakpoint()
    
    def echo(v): RU.terminal.echo(v)
    def echolines(v): RU.terminal.echolines(v)
    def error(v): RU.terminal.error(v)
    
class RequiresProcess():
    def __init__(self, p):
        if not isinstance(p, Process):
            raise RequiresProcessException

class RequiresNet():
    def __init__(self, p, user, us):
        # check based on logged in (can result in a false positive if the credentials are invalid)

        # home = RU.pathabs(Env.HOME)
        # with open(home/'data/currentuser.txt', 'r') as f:
        #     u = f.read()
        #     lg1 = u.splitlines()
        #     if len(lg1) > 0: user = lg1[0]
        #     else: user = ''
        # with open(home/'data/users.txt', 'r') as f:
        #     u = f.read()
        #     lg2 = u.splitlines()
        #     us = []
        #     for i in range(0,len(lg2),3):
        #         us.append(lg2[i])
        
        if user.strip() == '' or user not in us or len(us) == 0:            
            raise RequiresNetException

class RequiresWait():
    def __init__(self, p):
        try:
            if p.done is None:
                raise RequiresWaitException
        except AttributeError:
            raise RequiresWaitException