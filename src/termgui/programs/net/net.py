from termgui.objs import Utils, CLI, Textarea, String, UIStyle, LineNumbers, ObjectCollection, ObjectGrid
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess, RequiresWait
import scratchattach as sa

from termgui.programs.net.baseende import BaseEnde
# from termgui.programs.net.chatende import ChatEnde
# from termgui.programs.net.imginterface import ImgInterface

#packet sniffer / network monitor maybe?
#and utility for sending/recieving data in general...
def main(args:list[str], cli):
    # RequiresProcess(cli)

    a1 = args[0]

    home = Path(cli.get('home'))

    match a1:
        case 'connect':
            a2 = int(args[1])
            Utils.clrscreen()
        case 'login':
            try:
                a2 = args[1]
            except IndexError:
                cli.get('out').error('Missing argument `user`')
            else:
                try:
                    with open(home/'data/users.txt', 'r') as f:
                        us = f.read().splitlines()
                        users = []
                        for i in range(0,len(us),3):
                            users.append(us[i])
                        f.close()
                except FileNotFoundError:
                    cli.get('out').error('Invalid user')
                    with open(home/'data/users.txt', 'x') as f:
                        f.write('')
                        f.close()
                else:
                    if a2 not in us:
                        cli.get('out').error('Invalid user')
                    else:
                        try:
                            with open(home/'data/currentuser.txt', 'w') as f:
                                f.write(f'{a2}\n')
                                f.close()
                        except FileNotFoundError:
                            with open(home/'data/currentuser.txt', 'x') as f:
                                f.write(f'{a2}\n')
                                f.close()
        case 'logout':
            with open(home/f'data/currentuser.txt', 'w') as f:
                f.write('')
                f.close()
        case 'signup':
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
                home = Path(cli.get('home'))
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

                    home = Path(cli.get('home'))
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
                
            
            out = cli.get('out')
            out.echo('Sign up at: https://scratch.mit.edu/join, then enter infomration belo:;;;;;;;;;yeah')
            oldsubmit = out.onsubmit
            out.onsubmit = next
            out.setprompt(f'Username > ')