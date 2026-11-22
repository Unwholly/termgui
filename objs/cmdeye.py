from pynput import keyboard
from pynput.keyboard import Key
import pywinctl

class CmdEye:
    def __init__(self, hotkey:str):
        self.value = ''
        self.i = 0
        self.hotkey = hotkey

        self._onfire = self.event

        self.window = pywinctl.getActiveWindowTitle()

        self._started = False

    def onupdate(self, f): self._onupdate = f
    
    def event(self): pass

    def isopen(self): return pywinctl.getActiveWindowTitle() == self.window

    def inschar(self,ch:str): self.value = self.value[:self.i] + ch + self.value[self.i:]

    def pos(self)->int: return self.i#e (selfie)
    def _selfi(self)->int:return self.pos()

    def bind(self, f):
        self._onfire = f
        if not self._started: self.startlistener()

    def fire(self):
        if self.isopen():
            self._onfire()

    # def for_canonical(self, f):
    #     return lambda k: f(l.canonical(k))

    # def startlistener(self):
    #     self._started = True
    #     hotkey = keyboard.HotKey(
    #         keyboard.HotKey.parse(self.hotkey),
    #         self.fire)
    #     with keyboard.Listener(
    #             on_press=self.for_canonical(hotkey.press),
    #             on_release=self.for_canonical(hotkey.release)) as l:
    #         l.join()
    
    def startlistener(self):
        self._started = True

        h = keyboard.GlobalHotKeys({self.hotkey: self.fire})
        h.start()
        # with keyboard.GlobalHotKeys({self.hotkey: self.fire}) as h:
        #     h.join()
    
    def stop(self):
        raise keyboard.Listener.StopException()