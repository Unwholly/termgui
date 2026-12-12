from termgui.objs import Utils, CLI, Textarea, String, UIStyle, LineNumbers, ObjectCollection, ObjectGrid
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess, RequiresWait
import scratchattach as sa

from termgui import Env, RU

# from termgui.programs.net.baseende import BaseEnde
# from termgui.programs.net.chatende import ChatEnde
# from termgui.programs.net.imginterface import ImgInterface

#packet sniffer / network monitor maybe?
#and utility for sending/recieving data in general...

ARGS = [
    ['[-c, --connect]', 'connect to ...'],
    ['[-l, --login]', 'login with shortcut user name'],
    ['(-o, --logout)', 'log out'],
    ['(-s, --signup)', 'sign up'],
]

def main(args):
    cli = CLI.getcli()
    # RequiresProcess(cli)

    # RU.error(str(args))

    home = RU.gethome()

    cfg = RU.pathabs(f'{Env.XDG_CONFIG_HOME}/chat')
    cfgfile = cfg/'users'

    if not Path(cfg).is_dir(): os.mkdir(cfg)

    def readconfig()->tuple(str,dict):
        curry = ''
        usrs = {}
        try:
            with open(cfgfile, 'r') as f:
                lines = f.read().splitlines()
                for l in lines:
                    if l.strip() != '':
                        u,values=l.split('=')[0:2]
                        if u == '':
                            curry = values
                        else:
                            us,ps = values.split(':')
                            usrs[u]=(us,ps)

                f.close()
        except FileNotFoundError:
            with open(cfgfile, 'w') as f:
                f.write('')
                f.close()
            
        return (curry,usrs)
    
    def writeconfig(c:str,u:dict):
        with open(cfgfile, 'w') as f:
            if c != '':
                f.write(f'={c}\n')

            for un,lg in u.items():
                us,ps = lg
                f.write(f'{un}={us}:{ps}')

            f.close()

    def getcurrentuser(): return readconfig()[0]
    def setcurrentuser(us:str):
        c,u = readconfig()
        c = us
        writeconfig(c,u)
    
    def getuser(us:str): return readconfig()[1][us]
    def adduser(us:str,un:str,ps:str):
        c,u = readconfig()
        u[us] = (un,ps)
        writeconfig(c,u)

    if args.connect is not None:
        a2 = int(args.connect)
        Utils.clrscreen()
    elif args.login is not None:
        try:
            user = args.login
        except IndexError:
            RU.error('Missing argument `user`')
        else:
            curry,users = readconfig()

            if user not in users:
                RU.error('Invalid user')
            else:
                setcurrentuser(user)
    elif args.logout:
        setcurrentuser('')
    elif args.signup:
        RequiresWait(cli)

        username = ''
        password = ''
        user = ''

        def next(e):
            nonlocal username
            username = e.value

            curry,users = readconfig()

            if username in users:
                out.error('User already exists')
                out.onsubmit = next
                out.setprompt('Username > ')
            else:
                out.onsubmit = next2
                out.setprompt('Password > ')
        
        def next2(e):
            nonlocal password
            password = e.value

            try:
                s = sa.login(username, password)
            except sa.utils.exceptions.LoginFailure:
                out.error('Inccorect credentials, please try again!')
                out.onsubmit = next
                out.setprompt('Username > ')
            else:
                out.onsubmit = next3
                out.setprompt('System Username > ')

        def next3(e):
            nonlocal user
            nonlocal oldsubmit
            user = e.value

            curry,users = readconfig()

            if user in users:
                out.error('User already exists, choose another!')
                out.onsubmit = next3
                out.setprompt('System Username > ')
            else:
                out.onsubmit = oldsubmit

                home = RU.gethome()

                adduser(str(user), str(username), str(password))
                setcurrentuser(str(user))

                cli.done()
        
        out = RU.terminal
        out.echo('Sign up at: https://scratch.mit.edu/join, then enter infomration belo:;;;;;;;;;yeah')
        oldsubmit = out.onsubmit
        out.onsubmit = next
        out.setprompt(f'Username > ')