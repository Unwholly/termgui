from . import Process, Env
from .exceptions import *
from pathlib import Path

class RequiresProcess():
    def __init__(self, p):
        if not isinstance(p, Process):
            raise RequiresProcessException

class RequiresNet():
    def __init__(self, p):
        # check based on logged in (can result in a false positive if the credentials are invalid)

        home = Path(Env.home)
        with open(home/'data/currentuser.txt', 'r') as f:
            u = f.read()
            lg1 = u.splitlines()
            if len(lg1) > 0: user = lg1[0]
            else: user = ''
        with open(home/'data/users.txt', 'r') as f:
            u = f.read()
            lg2 = u.splitlines()
            us = []
            for i in range(0,len(lg2),3):
                us.append(lg2[i])
        
        if user.strip() == '' or user not in us or len(us) == 0:            
            raise RequiresNetException

class RequiresWait():
    def __init__(self, p):
        try:
            if p.done is None:
                raise RequiresWaitException
        except AttributeError:
            raise RequiresWaitException