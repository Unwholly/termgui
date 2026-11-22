from pynput import keyboard
from pynput.keyboard import Key
import ansi
# from ansi import Ansi, Style, SGR, Color, Move, Erase, Screen, Private, KB
import sys
from datetime import datetime
import pywinctl
import shutil

from ansicli import Ansi, Erase, Cursor

class CLI:
    def __init__(self, sender:str) -> None:
        self.inp = ''
        self.i = 0
        self.cmds = {
            'exit': ['/quit', '/exit', '/stop', '/q', '/e', '/s'],
            'help': ['/help', '/?', '/h']
        }
        self.acmds = []

        self.send = False
        self.exit = False

        self.sender = sender

        self.window = pywinctl.getActiveWindowTitle()

        for k,v in self.cmds.items():
            for i in v: self.acmds.append(i)

    def getsize(self): return shutil.get_terminal_size()

    def isopen(self): return pywinctl.getActiveWindowTitle() == self.window

    def getsend(self): return self.send
    def getmsg(self): return self.inp

    def ssw(self, s:str): sys.stdout.write(s)

    def msg(self, formattedtime:str, sender:str, msg:str):
        self.ssw(Ansi.CR)
        self.ssw(Erase.ER2EOL)
        # self.ssw(f'[{formattedtime}] <{ansi.col(Color.YELLOW)}{sender}{ansi.col(Color.DEFAULT)}> {msg}')
        self.ssw(f'[{formattedtime}] <{sender}> {msg}')
        self.ssw(Ansi.LF)
        self.ssw(Ansi.CR)
    
    def othermsg(self, formattedtime:str, sender:str, msg:str):
        self.ssw(Ansi.CR)
        self.ssw(Erase.ER2EOL)
        # self.ssw(f'[{formattedtime}] <{ansi.col(Color.YELLOW)}{sender}{ansi.col(Color.DEFAULT)}> {msg}')
        self.ssw(f'[{formattedtime}] <{sender}> {msg}')
        self.ssw(Ansi.LF)
        self.ssw(Ansi.CR)
        self.ssw(self.inp)
        self.ssw(Ansi.CR)
        self.ssw(Cursor.left(self.i))

    def sent(self):
        self.send = False
        self.inp = ''

    def inschar(self,ch:str): self.inp = self.inp[:self.i] + ch + self.inp[self.i:]

    def upd(self):
        self.ssw(Ansi.CR)
        self.ssw(Erase.ER2EOL)
        self.ssw(self.inp)
        self.ssw(Ansi.CR)
        if self.i > 0: self.ssw(Cursor.right(self.i))

        sys.stdout.flush()

    def on_press(self, key):
        if self.isopen() and not self.send:
            # self.ssw(str(Style.BOLD))
            try:
                self.inschar(key.char)
                self.i += 1
            except AttributeError:
                match key:
                    case Key.space:
                        self.inschar(' ')
                        self.i += 1
                    case Key.enter:
                        if self.inp in self.cmds['exit']:
                            self.exit = True
                        else:
                            self.msg(datetime.now().strftime('%H:%M:%S'), self.sender, self.inp)
                            self.send = True
                            self.i = 0
                        # self.inp = ''
                    case Key.backspace:
                        if len(self.inp) > 0:
                            self.inp = self.inp[:self.i-1] + self.inp[self.i:]
                            self.i = max(0, self.i-1)
                    case Key.left:
                        self.i = max(0, self.i-1)
                    case Key.right:
                        self.i = min(len(self.inp), self.i+1)
            self.upd()

    def on_release(self, key):
        if self.isopen():
            if key == keyboard.Key.esc:
                # Stop listener
                return False

    def startlistener(self):
        listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release)
        listener.start()

    def stop(self):
        raise keyboard.Listener.StopException()
    
    def shouldstop(self): self.exit