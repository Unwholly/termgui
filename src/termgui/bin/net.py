from termgui import lib

Env = lib('env').Env
Utils = lib('ui/utils').Utils
CLI = lib('ui/cli').CLI
ret = lib('ret').ret

import scratchattach as sa


RU = lib('runutils')

#packet sniffer / network monitor maybe?
#and utility for sending/recieving data in general...

ARGS = [
    ['[-c, --connect]', 'connect to ...'],
    ['[-l, --login]', 'login with shortcut user name'],
    ['(-o, --logout)', 'log out'],
    ['(-s, --signup)', 'sign up'],
]

def main(args):
    config = lib('net/config')
    cli = CLI.getcli()

    home = RU.gethome()
    cli.awaitret()

    if args.connect is not None:
        a2 = int(args.connect)
        Utils.clrscreen()
    elif args.login is not None:
        try:
            user = args.login
        except IndexError:
            RU.error('Missing argument `user`')
        else:
            users = config.getusers()

            if user not in users:
                RU.error('Invalid user')
            else:
                config.setcurrentuser(user)
    elif args.logout:
        config.setcurrentuser('')
    elif args.signup:
        username = ''
        password = ''
        user = ''

        def next(e):
            nonlocal username
            username = e.value

            users = config.getusers()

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

            users = config.getusers()

            if user in users:
                out.error('User already exists, choose another!')
                out.onsubmit = next3
                out.setprompt('System Username > ')
            else:
                out.onsubmit = oldsubmit

                home = RU.gethome()

                config.adduser(str(user), str(username), str(password))
                config.setcurrentuser(str(user))

                cli.stop()
        
        out = Env.terminal
        out.echo('Sign up at: https://scratch.mit.edu/join, then enter infomration belo:;;;;;;;;;yeah')
        oldsubmit = out.onsubmit
        out.onsubmit = next
        out.setprompt(f'Username > ')