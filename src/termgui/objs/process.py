from .cli import CLI
from .uiobject import UIObject
import shutil
import readchar as rc
from threading import Thread
from pyee.base import EventEmitter

class Process(CLI):
    EVENT_KEYPRESS = 'keypress'
    EVENT_AFTERKEYPRESS = 'afterkeypress'

    def __init__(self, onexit=None) -> None:
        self.returnto = CLI.getcli()
        super().__init__()

        self.onexit = onexit

    def stop(self):
        super().stop()
        CLI.setcli(self.returnto)

        if self.onexit is not None: self.onexit()
    
    def exit(self): self.stop()