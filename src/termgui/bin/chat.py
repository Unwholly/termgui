from termgui import lib

Utils = lib('ui/utils').Utils
String = lib('ui/string').String
UIStyle = lib('ui/uistyle').UIStyle
Textbox = lib('ui/textbox').Textbox
Log = lib('ui/log').Log
ObjectCollection = lib('ui/objectcollection').ObjectCollection
CLI = lib('ui/cli').CLI

RU = lib('runutils')
RequiresNet = RU.RequiresNet

NetConn = lib('net/netconn').NetConn

from ansicli import Color
import readchar as rc
import scratchattach as sa

ARGS = [
    ['[--connect, -c]', 'connect to a host. supply host address.']
]

def main(args):
    netconn = lib('net/netconn')
    config = lib('net/config')
    NetConn = netconn.NetConn

    cfg = config.cfg

    cli = CLI.getcli()

    home = RU.gethome()
       
    data = config.readconfig()
    RequiresNet(cli, data['current'], data['users'])
    
    u = config.getcurrentuser()
    usr = config.getuser(u)
    us = usr['username']
    ps = usr['password']

    session = sa.login(us,ps)

    if args.connect is not None:
        cli.awaitret()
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
            cli.stop()
        
        inp.bind(rc.key.CTRL_X, exit)

        poll.start()

        # First, initiate the connection via a handshake
        
        # Then, continue listening and send when needed

        # Utils.ssw(Utils.goto(9,9))
    else:
        return