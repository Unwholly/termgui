from termgui import lib
import os
from pathlib import Path

RU = lib('runutils')
Env = lib('env').Env

cfg = RU.pathabs(f'{Env.XDG_CONFIG_HOME}/chat')
cfgfile = cfg/'users'

if not Path(cfg).is_dir(): os.mkdir(cfg)

def readconfig()->dict:
    curry = ''
    usrs = {}
    try:
        with open(cfgfile, 'r') as f:
            lines = f.read().splitlines()
            for l in lines:
                if l.strip() != '':
                    u,values=l.split('=', 1)
                    if u == '':
                        curry = values
                    else:
                        us,ps = values.split(':', 1)
                        usrs[u]={'username': us, 'password': ps}

            f.close()
    except FileNotFoundError:
        with open(cfgfile, 'w') as f:
            f.write('')
            f.close()
        
    return {'current': curry, 'users': usrs}

def writeconfig(data:dict):
    current = data['current']
    users = data['users']
    with open(cfgfile, 'w') as f:
        if current != '':
            f.write(f'={current}\n')

        for user,login in users.items():
            username = login['username']
            password = login['password']
            f.write(f'{user}={username}:{password}')

        f.close()

def getcurrentuser(): return readconfig()['current']
def getusers(): return readconfig()['users']
def setcurrentuser(us:str):
    data = readconfig()
    data['current'] = us
    writeconfig(data)

def getuser(us:str): return getusers().get(us)
def adduser(us:str,un:str,ps:str):
    data = readconfig()
    data['users'][us] = {'username': un, 'password': ps}
    writeconfig(data)