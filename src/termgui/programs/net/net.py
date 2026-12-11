from termgui.objs import Utils, CLI, Textarea, String, UIStyle, LineNumbers, ObjectCollection, ObjectGrid
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess, RequiresWait
import scratchattach as sa

from termgui import Env

from termgui.programs.net.baseende import BaseEnde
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
    # RequiresProcess(cli)

    home = Path(Env.home)

    # Env.terminal.echo(str(args))

    if args.connect is not None:
        a2 = int(args.connect)
        Utils.clrscreen()
    elif args.login:
        try:
            a2 = args.login
        except IndexError:
            Env.terminal.error('Missing argument `user`')
        else:
            try:
                with open(home/'data/users.txt', 'r') as f:
                    us = f.read().splitlines()
                    users = []
                    for i in range(0,len(us),3):
                        users.append(us[i])
                    f.close()
            except FileNotFoundError:
                Env.terminal.error('Invalid user')
                with open(home/'data/users.txt', 'x') as f:
                    f.write('')
                    f.close()
            else:
                if a2 not in us:
                    Env.terminal.error('Invalid user')
                else:
                    try:
                        with open(home/'data/currentuser.txt', 'w') as f:
                            f.write(f'{a2}\n')
                            f.close()
                    except FileNotFoundError:
                        with open(home/'data/currentuser.txt', 'x') as f:
                            f.write(f'{a2}\n')
                            f.close()
    elif args.logout is not None:
        with open(home/f'data/currentuser.txt', 'w') as f:
            f.write('')
            f.close()
    elif args.signup:
        RequiresWait(cli)

        username = ''
        password = ''
        user = ''

        def next(e):
            nonlocal username
            username = e.value

            users = []
            
            try:
                with open(home/'data/users.txt', 'r') as f:
                    us = f.read().splitlines()
                    for i in range(0,len(us),3):
                        users.append(us[i+1])
                    f.close()
            except FileNotFoundError:
                with open(home/'data/users.txt', 'x') as f:
                    f.write('')
                    f.close()
            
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

            users = []
            home = Path(Env.home)
            try:
                with open(home/'data/users.txt', 'r') as f:
                    us = f.read().splitlines()
                    for i in range(0,len(us),3):
                        users.append(us[i])
                    f.close()
            except FileNotFoundError:
                with open(home/'data/users.txt', 'x') as f:
                    f.write('')
                    f.close()
            if user in users:
                out.error('User already exists, choose another!')
                out.onsubmit = next3
                out.setprompt('System Username > ')
            else:
                out.onsubmit = oldsubmit

                home = Path(Env.home)
                try:
                    with open(home/f'data/users.txt', 'x') as f:
                        f.write('')
                        f.close()
                except FileExistsError:
                    pass
                    
                try:
                    with open(home/f'data/currentuser.txt', 'x') as f:
                        f.write('')
                        f.close()
                except FileExistsError:
                    pass
                
                with open(home/f'data/users.txt', 'a') as f:
                    f.write(f'{user}\n')
                    f.write(f'{username}\n')
                    f.write(f'{password}\n')
                    f.close()
                with open(home/f'data/currentuser.txt', 'w') as f:
                    f.write(user)
                    f.close()

                cli.done()
        
        out = Env.terminal
        out.echo('Sign up at: https://scratch.mit.edu/join, then enter infomration belo:;;;;;;;;;yeah')
        oldsubmit = out.onsubmit
        out.onsubmit = next
        out.setprompt(f'Username > ')