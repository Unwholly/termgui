from termgui.objs import Utils, Textarea, String, UIStyle, Textbox, Log, ObjectCollection, ObjectGrid
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess
from termgui.runutils import RequiresNet
from termgui.exceptions import RequiresNetException

# from termgui.programs.net.tcpsegment import TCPSegment
from termgui.programs.net.baseende import BaseEnde
from termgui.programs.net.chatende import ChatEnde
from termgui.programs.net.imginterface import ImgInterface
from termgui.programs.net.netconn import NetConn

import scratchattach as sa

def main(args:list[str], cli):
    RequiresProcess(cli)
    RequiresNet(cli)

    home = Path(cli.get('home'))

    with open(home/'data/currentuser.txt', 'r') as f:
        u = f.read().splitlines()
        user = u[0]
        f.close()
    with open(home/'data/users.txt', 'r') as f:
        u = f.read().splitlines()
        i = u.index(user)
        us = u[i+1]
        ps = u[i+2]
        f.close()

    session = sa.login(us,ps)

    a1 = args[0]

    match a1:
        case 'connect':
            a2 = int(args[1])
            Utils.clrscreen()

            try:
                with open(home/f'data/.{us}.txt', 'x') as f:
                    f.write('')
                    f.close()
            except FileExistsError:
                pass
            
            imgs = {}
            with open(home/f'data/.{us}.txt', 'r') as f:
                im = f.read().splitlines()
                for i in range(0,len(im),2):
                    imgs[im[i]] = im[i+1]
                f.close()
            
            # basically the port???
            if 'COM' in imgs:
                myaddr = int(imgs['COM'])
            else:
                myaddr = session.create_project(title='COM').id
                with open(home/f'data/.{us}.txt', 'a') as f:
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
                        conn.sendplain(str(e.value))

            def reciever(sourceaddr: int, content: str):
                log.log(content)
    
            conn = NetConn(myaddr, a2, session)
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
