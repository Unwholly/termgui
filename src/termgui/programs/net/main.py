from imginterface import ImgInterface
# from cli import CLI
from slot import Slot
import time
import struct
from datetime import datetime, timezone

from ende import Ende
from PIL import Image
import sys

import ansicli as ac
from termcli.objs.utils import Utils as u
from termcli import ui
from ansicli import Color, Cursor, SGR, Ansi, BgColor
import shutil

from y import Y

def getsec()->int: return datetime.now().second
def getmin()->int: return datetime.now().minute
def gettimer()->int: return (getmin()*60) + getsec()

hs = []

NAMEMIN = 1
NAMEMAX = 16
MAXSLOTS = 16
SLOTSIZE = NAMEMAX+2
UPDATEDELAYMS = 600
UPDATETIMEOUTDELAYSEC = 5
TIMEOUTSECS = 200
ALLOWCTRLCHARS = True
USEBELL = True

USETIMEOUT = False

Y.messageid = 0

cmds = {
    'exit': ['/quit', '/exit', '/stop', '/q', '/e', '/s'],
    'help': ['/help', '/?', '/h'],
    'other': ['/slot']
}
acmds = []
for k,v in cmds.items():
    for i in v: acmds.append(i)

user = ImgInterface(1440269639, ('QyPzyOV4Ncza3KM9PuTu', 'gzNc=eEt-h4-?vyJer8*.qCver[PaZsxqi'), slotsize=SLOTSIZE,maxslots=MAXSLOTS)
# user.sendimg()
# 1/0

username = 'Jan'
username = input('Enter nickname > ')

while len(username.encode()) < NAMEMIN or len(username.encode()) > NAMEMAX:
    print(f'username must be between {NAMEMIN} and {NAMEMAX} bytes!')
    username = input('Enter nickname > ')

DEBUG = username == '.'

def msg(self, formattedtime:str, sender:str, msg:str):
    self.ssw(f'[{formattedtime}] <{sender}> {msg}')

users = []

e = user.getende()

slotbytes = []
slotusers = []
slotusersids = []
slotlastmsgid = {}

def reslots(slotbytes:list,slotusers:list,slotusersids:list,slotlastmsgid:dict):
    for i in range(MAXSLOTS):
        sc = e.getslotcode(i)
        slotbytes.append(sc)
        so = (i+1)*2048
        if sc == Slot.INUSE:
            if USETIMEOUT and (abs(gettimer() - e.getslottimer(i)) > TIMEOUTSECS):
                e.setslotcode(i,Slot.FREE)
                e.setbytes(so+2,[0,0])
                slotusers.append('')
            else:
                slotusers.append(e.getslotname(i))
                slotusersids.append(i)
                if str(i) not in slotlastmsgid:
                    slotlastmsgid[str(i)] = struct.unpack('>H',bytearray(e.getbytes(so+2,2)))[0]
        else:
            e.setbytes(so+2,[0,0])
            slotusers.append('')

user.reloadimg() # limit slot collision
slotbytes = []
slotusers = []
slotusersids = []
slotlastmsgid = {}
reslots(slotbytes, slotusers, slotusersids, slotlastmsgid)

if username in slotusers:    
    while username in slotusers or (len(username.encode()) < NAMEMIN or len(username.encode()) > NAMEMAX):
        if username in slotusers:
            print(f'username "{username}" is in use! please enter a new one')
        else:
            print(f'username must be between {NAMEMIN} and {NAMEMAX} bytes! please enter a new one')
        
        username = input('Enter nickname > ')

    DEBUG = username == '.'

prompt = ui.String(0,-1,'yuh >')
inp = ui.Textbox(7, -1, -1, textcolor=Color.WHITE,bgcolor=Color.BLACK)
log = ui.Log(0,-2,-1,-1)
# ulist = ui.Log(-11,0,shutil.get_terminal_size().columns-10,shutil.get_terminal_size().lines)
screen = ui.Screen(prompt, inp, log)

def refresh():
    ul = sorted([i for i in slotusers if i != ''])

    screen.erase()
    screen.draw()

    # u.ssw(f'{Cursor.goto(0, shutil.get_terminal_size().columns-10)}')
    for i in range(len(ul)):
        us = ul[i]
        u.ssw(f'{Cursor.goto(i+1, shutil.get_terminal_size().columns-10)}{us}{SGR.RESET}', flush=False)
        # u.ssw(f'{us}{SGR.RESET}{Ansi.LF}{Cursor.left(shutil.get_terminal_size().columns-10)}', flush=True)
    
    u.ssw()
    inp.focus()

myslot = -1
i = 0

for b in slotbytes:
    if b != Slot.INUSE and myslot == -1:
        if not DEBUG:
            myslot = i
            e = user.getende()

            e.setslot(myslot, Slot.INUSE, username.ljust(NAMEMAX, '\x00'))
            e.setslottimer(myslot, gettimer())

            user.sendimg()
    elif b == Slot.INUSE:
        # users.append(bytearray(slotusers[i]).decode())
        users.append(slotusers[i])
    i += 1

slotbytes = []
slotusers = []
slotusersids = []
reslots(slotbytes, slotusers, slotusersids, slotlastmsgid)

# print(users, len(users[0]))

if myslot == -1 and not DEBUG:
    print('Erorr! Slots full, check back later!')
    # cli.stop()

def freemyslot():
    if not DEBUG:
        e = user.getende()

        e.setslotcode(myslot,0)
        e.setbytes(o+2,[0,0])

        user.sendimg()

        # 1/0

o = (myslot+1)*2048

# print(o)

print('\t'.join(users))

lastupdate = time.time()
lastupdatetimout = time.time()

Y.lastmsg = ''

def update(slotbytes:list,slotusers:list,slotusersids:list,slotlastmsgid:dict):
    user.reloadimg()
    reslots(slotbytes, slotusers, slotusersids, slotlastmsgid)
    n = 0
    # print(slotusers, slotusersids, slotlastmsgid)

    # e = user.getende()
    # data = e.decstr(o)
    # # refresh()
    # if data['id'] != Y.messageid:
    #     log.addvalue(f'{Color.YELLOW}Failed to send message. Retrying 1/1...')
    #     refresh()
    #     e.encstr(o, Y.lastmsg, Y.messageid)
    #     user.sendimg()

    for i in slotusersids:
        if i != myslot:
            so = (i+1)*2048
            id = struct.unpack('>H',bytearray(e.getbytes(so+2,2)))[0]
            # print(id, slotlastmsgid[str(i)])
            if id > slotlastmsgid[str(i)]:
                if id - slotlastmsgid[str(i)] > 1:
                    logmsg(f'xx:xx:xx', slotusers[i], f'{Color.YELLOW}[{id-slotlastmsgid[str(i)]-1} missed message(s)]{Color.DEFAULT}')
                data = e.decstr(so)
                # print(data)
                hs.append(data)
                tm = datetime.fromtimestamp(data['timestamp'], tz=timezone.utc).astimezone().strftime("%H:%M:%S")
                logmsg(tm, slotusers[i], bytearray(data['content']).decode())
                slotlastmsgid[str(i)] = id
        n += 1

def logmsg(t:str,u:str,c:str, me:bool=False):
    log.addvalue(f'[{t}] {u}: {c}')

    if USEBELL and not me: sys.stdout.write('\x07')

    refresh()

Y.stop = False

def send(msg:str):
    e = user.getende()
    if msg in acmds:
        if msg in cmds['exit']:
            Y.stop = True
        elif msg in cmds['help']:
            log.addvalue(f':p')
        elif msg == '/slot':
            log.addvalue(f'{Color.CYAN}{str(myslot)}{Color.DEFAULT}')
        refresh()
    elif DEBUG:
        ms = msg.split(' ')
        cmd = ms[0]
        match cmd:
            case 'probe':
                user.reloadimg()
                e = user.getende()

                try:
                    arg = ms[1]
                    
                    slot = int(arg)
                    so = (slot+1)*2048
                    data = e.decstr(so)

                    log.addvalue(f'{Color.BLUE}Probing Slot {Color.CYAN}{slot}{Color.BLUE} (byte {Color.CYAN}{so}{Color.BLUE}){Color.DEFAULT}')

                    if len(ms) > 2 and '-r' in ms or '-b' in ms or '-rb' in ms or '-br' in ms:
                        if '-b' in ms:
                            log.addvalue(str({'code': e.getslotcode(slot), 'name': e.getslotname(slot).encode(), 'timer': bytearray(struct.pack('>H', e.getslottimer(slot)))}))
                            log.addvalue(str(data))
                        elif '-rb' in ms or '-br' in ms:
                            log.addvalue(str({'code': e.getslotcode(slot), 'name': e.getslotname(slot), 'timer': e.getslottimer(slot)}))
                            log.addvalue(str({'code': e.getslotcode(slot), 'name': e.getslotname(slot).encode(), 'timer': bytearray(struct.pack('>H', e.getslottimer(slot)))}))
                            log.addvalue(str(data))
                        else:
                            log.addvalue(str({'code': e.getslotcode(slot), 'name': e.getslotname(slot), 'timer': e.getslottimer(slot)}))
                            log.addvalue(str(data))
                    else:
                        try:
                            tm = datetime.fromtimestamp(data['timestamp'], tz=timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S")
                            u = slotusers[slot]
                            if u == '':
                                try:
                                    u = e.getslotname(slot)
                                except:
                                    u = f'{Color.RED}Error{Color.DEFAULT}'
                            sdata = e.getslot(slot)
                            tout = e.getslottimer(slot)
                            log.addvalue(f'c: {Color.BLUE if sdata[0] != Slot.INUSE else Color.GREEN}{sdata[0]}{Color.DEFAULT} | u: {Color.BLUE}{sdata[1]}{Color.DEFAULT} | t: {Color.RED if abs(gettimer() - e.getslottimer(slot)) > TIMEOUTSECS else Color.BLUE}{tout}{Color.DEFAULT}')

                            c = bytearray(data['content']).decode()
                            log.addvalue(f'i: {Color.BLUE}{data['id']}{Color.DEFAULT} | u: {Color.BLUE}{u}{Color.DEFAULT} | tm: {Color.BLUE}{tm}{Color.DEFAULT} | msg: {Color.BLUE}{c}{Color.DEFAULT}')
                        except:
                            log.addvalue(f'{Color.YELLOW}Caution: Contains invalid or corrupted data.{Color.DEFAULT}')
                        
                except IndexError:
                    log.addvalue(f'{Color.RED}Invalid usage of probe! Expected a slot number, e.g.: probe 0{Color.DEFAULT}')
                except ValueError:
                    log.addvalue(f'{Color.RED}Please enter a valid slot number!')
            case 'er':
                e = user.getende()
                try:
                    arg = ms[1]
                    
                    slot = int(arg)
                    so = (slot+1)*2048

                    log.addvalue(f'{Color.BLUE}Erasing message from slot {Color.CYAN}{slot}{Color.BLUE} (byte {Color.CYAN}{so}{Color.BLUE}){Color.DEFAULT}')

                    e.encstr(so,'',e.decstr(so)['id'])

                    user.sendimg()
                    user.reloadimg()

                    e = user.getende()

                    m = e.decstr(so)
                    # log.addvalue(m)
                    if len(m['content']) == 0:
                        log.addvalue(f'{Color.GREEN}Erasure successful{Color.DEFAULT}')
                    else:
                        log.addvalue(f'{Color.RED}Erasure failed{Color.DEFAULT}')
                except:
                    log.addvalue(f'{Color.RED}Unknown error{Color.DEFAULT}')
            case 'fs':
                e = user.getende()
                try:
                    arg = ms[1]
                    
                    slot = int(arg)
                    so = (slot+1)*2048

                    log.addvalue(f'{Color.BLUE}Freeing Slot {Color.CYAN}{slot}{Color.DEFAULT}')

                    e.setslotcode(slot, Slot.FREE)
                    e.setbytes(so+2,[0,0])

                    user.sendimg()
                except IndexError:
                    log.addvalue(f'{Color.RED}Invalid usage of fs! Expected a slot number, e.g.: fs 0{Color.DEFAULT}')
                except ValueError:
                    log.addvalue(f'{Color.RED}Please enter a valid slot number!')
            case 'ws':
                e = user.getende()
                try:
                    arg = ms[1]
                    
                    slot = slotusers.index(arg)

                    log.addvalue(f'{Color.BLUE}Slot for {Color.CYAN}{arg}{Color.BLUE}: {Color.CYAN}{slot}{Color.DEFAULT}')
                except IndexError:
                    log.addvalue(f'{Color.RED}Invalid usage of fs! Expected a slot number, e.g.: fs 0{Color.DEFAULT}')
                except ValueError:
                    log.addvalue(f'{Color.RED}Please enter a valid slot number!')

        refresh()
    else:
        Y.sending = True
        Y.lastmsg = msg
        # print('> ', msg)
        # e.setstr(o, msg)
        if msg == '.grass':
            g = Ende(Image.open('img/grass2.png'),1)
            pixels = g._getpixelsflat(0,5*16)
            d = '\n'
            for i in range(0,len(pixels),3):
                r = pixels[i]
                g = pixels[i+1]
                b = pixels[i+2]
                rgb = BgColor.colrgb(r,g,b)
                d += rgb+' '+BgColor.OFF
                if (i)%48==0 and i > 0: d += '\n'
        
            msg = d

        Y.messageid += 1
        e.encstr(o, msg, Y.messageid)
        data = e.decstr(o)
        tm = datetime.fromtimestamp(data['timestamp'], tz=timezone.utc).astimezone().strftime("%H:%M:%S")
        logmsg(tm, username, bytearray(data['content']).decode(), me=True)
        # inp.draw('')
        # print(e.decstr(o))
        hs.append(e.decstr(o))
        user.sendimg()
        Y.sending = False

inp.onsubmit(send)

screen.erase()
refresh()

try:
    while not Y.stop and inp.eye.isrunning:
        try:
            # it waits for message to send
            if (time.time()-lastupdate) >= UPDATEDELAYMS/1000 and not DEBUG and not Y.sending:
                e = user.getende()
                slotbytes = []
                slotusers = []
                slotusersids = []
                # slotlastmsgid = {}
                update(slotbytes,slotusers,slotusersids,slotlastmsgid)
                lastupdate = time.time()
                e = user.getende()
            elif DEBUG:
                slotbytes = []
                slotusers = []
                slotusersids = []
                reslots(slotbytes, slotusers, slotusersids, slotlastmsgid)
            
            if USETIMEOUT:
                if abs(time.time()-lastupdatetimout) >= UPDATETIMEOUTDELAYSEC and not DEBUG:
                    e = user.getende()
                    e.setslottimer(myslot,gettimer())
                    lastupdatetimout = time.time()
                    user.sendimg()
        except KeyboardInterrupt:
            Y.stop = True
            freemyslot()
        # msg = input('> ')
except KeyboardInterrupt:
    # Y.messageid += 1
    # e.encstr(o, f'{Color.RED}-', Y.messageid)
    # data = e.decstr(o)
    # tm = datetime.fromtimestamp(data['timestamp'], tz=timezone.utc).astimezone().strftime("%H:%M:%S")
    # logmsg(tm, username, bytearray(data['content']).decode())
    # # inp.draw('')
    # # print(e.decstr(o))
    # hs.append(e.decstr(o))
    # user.sendimg()

    Y.stop = True

    freemyslot()
    # raise

# if Y.stop:
freemyslot()

# freemyslot()

# cli.stop()
