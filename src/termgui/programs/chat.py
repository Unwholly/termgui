from termgui import Utils, String, UIStyle, Textbox, Log, ObjectCollection, CLI
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
from termgui.runutils import RequiresProcess
from termgui.runutils import RequiresNet

from termgui.programs.net.netconn import NetConn

from termgui import Env, RU

import scratchattach as sa

import os

ARGS = [
    ['[--connect, -c]', 'connect to a host. supply host address.']
]

def main(args):
    cli = CLI.getcli()

    RequiresProcess(cli)

    home = RU.gethome()

    cfg = RU.pathabs(f'{Env.XDG_CONFIG_HOME}/chat')
    cfgfile = cfg/'users'

    if not Path(cfg).is_dir(): os.mkdir(cfg)

    def readconfig():
        curry = ''
        usrs = {}
        try:
            with open(cfgfile, 'r') as f:
                lines = f.read().splitlines()
                for l in lines:
                    if l.strip() != '':
                        u,values=l.split('=')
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

            for un,lg in u:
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
    
    user,us = readconfig()
    RequiresNet(cli, user, us)
    
    u = getcurrentuser()
    us,ps = getuser(u)


    session = sa.login(us,ps)

    if args.connect is not None:
        Utils.clrscreen()

        try:
            with open(f'{cfg}/.{us}', 'x') as f:
                f.write('')
                f.close()
        except FileExistsError:
            pass
        
        imgs = {}
        with open(f'{cfg}/.{us}', 'r') as f:
            im = f.read().splitlines()
            for i in range(0,len(im),2):
                imgs[im[i]] = im[i+1]
            f.close()
        
        # basically the port???
        if 'COM' in imgs:
            myaddr = int(imgs['COM'])
        else:
            myaddr = session.create_project(title='COM').id
            with open(f'{cfg}/.{us}', 'a') as f:
                f.write('COM\n')
                f.write(str(myaddr)+'\n')
                f.close() 

        # conn.establish(a2)

        def onsubmit(e):
            match e.value:
                case 'sz':
                    log.log(f'{Color.BLUE}{conn.ende.im.size}{Color.DEFAULT}')
                case _:
                    log.log(f'{Color.MAGENTA}{e.value}{Color.DEFAULT}')
                    inp.draw()
                    conn.sendplain(str(e.value))

        def reciever(sourceaddr: int, content: str):
            log.log(content)

        conn = NetConn(myaddr, args.connect, session)
        poll = conn.addpoll(600, reciever)
        
        screen = ObjectCollection(cli)
        screen.pos(x=0,y=0)
        screen.size(w=cli.getw(), h=cli.geth())

        prompt = String(screen, value='chat >')
        prompt.pos(x=0,y=0,dir=UIStyle.BOTTOMLEFT)
        prompt.style.color = Color.MAGENTA

        inp = Textbox(screen, onsubmit=onsubmit)
        inp.pos(x=prompt.getw()+1,y=0,dir=UIStyle.BOTTOMLEFT)
        inp.size(w=screen.getw()-(inp.getx()+16), h=1)

        log = Log(screen)
        log.size(w=screen.getw()-16, h=screen.geth()-1)

        info = ObjectCollection(screen)
        # info.pos(x=16, dir=UIStyle.TOPRIGHT)
        info.pos(x=cli.getw()-16)
        info.size(w=16,h=cli.geth())
        String(info, value='^X', style=UIStyle(
            x=0,y=0,
            dir=UIStyle.BOTTOMLEFT,
            invert=True
        ))
        String(info, value='Exit', style=UIStyle(
            x=4,y=0,
            dir=UIStyle.BOTTOMLEFT
        ))

        inp.focus()
        cli.draw()

        def exit():
            nonlocal screen
            conn.removepoll(reciever)
            
            screen.unlisten()
            screen.hide()

            Utils.clrscreen()
            cli.exit()
        
        inp.bind(rc.key.CTRL_X, exit)

        poll.start()

        # First, initiate the connection via a handshake
        
        # Then, continue listening and send when needed

        # Utils.ssw(Utils.goto(9,9))
    else:
        cli.exit()