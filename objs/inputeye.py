# from pynput import keyboard
# from pynput.keyboard import Key
import pywinctl
import readchar as rc
from threading import Thread
from pyee.base import EventEmitter

class InputEye:
    def __init__(self,autostart:bool=True):
        self.value = ''
        self.i = 0

        self._onsumbit = self.valueevent
        self._onupdate = self.valueevent

        try:
            self.window = pywinctl.getActiveWindowTitle()
        except:
            # Linux?
            self.window = ''

        self.paused = False

        self.isrunning = False
        
        self.ee = EventEmitter()

        if autostart: self.startlistener()

        self.ee.on('press', self.on_press)
    
    def onsubmit(self, f): self._onsubmit = f
    def onupdate(self, f): self._onupdate = f

    def pause(self): self.paused = True
    def unpause(self): self.paused = False
    
    def valueevent(self, value:str): pass

    def isopen(self):
        try:
            return pywinctl.getActiveWindowTitle() == self.window
        except:
            return True

    def inschar(self,ch:str): self.value = self.value[:self.i] + ch + self.value[self.i:]

    def pos(self)->int: return self.i#e (selfie)
    def _selfi(self)->int:return self.pos()

    def on_press(self, key):
        if self.isopen() and not self.paused:
            match key:
                # case rc.key.space:
                #     self.inschar(' ')
                #     self.i += 1
                case rc.key.ENTER:
                    v=self.value
                    self.value = ''
                    self._onsubmit(v)
                    self.i = 0
                case rc.key.BACKSPACE:
                    if len(self.value) > 0:
                        self.value = self.value[:self.i-1] + self.value[self.i:]
                        self.i = max(0, self.i-1)
                case rc.key.LEFT:
                    self.i = max(0, self.i-1)
                case rc.key.RIGHT:
                    self.i = min(len(self.value), self.i+1)
                case _:
                    self.inschar(key)
                    self.i += 1
            
            self._onupdate(self.value)
    
    def thread_loop(self):
        try:
            while True:
                key = rc.readkey()

                self.ee.emit('press', key)
        except KeyboardInterrupt:
            self.isrunning = False

    # idk lol
    # def on_release(self, key):
    #     if self.isopen() and not self.paused:
    #         if key == keyboard.Key.esc:
    #             # Stop listener
    #             return False

    def startlistener(self):
        listener = Thread(target=self.thread_loop)
        self.isrunning = True
        listener.start()

    # def stop(self):
    #     raise keyboard.Listener.StopException()