from termgui import lib

CLI = lib('ui/cli').CLI

class Process(CLI):
    EVENT_KEYPRESS = 'keypress'
    EVENT_AFTERKEYPRESS = 'afterkeypress'

    def __init__(self, onexit=None) -> None:
        self.returnto = CLI.getcli()
        super().__init__()

        self.doesret = False
        self.onexit = onexit

    def awaitret(self):
        self.doesret = True

    def ret(self, *args): self.rethandler(*args)

    def stop(self, *args):
        super().stop()
        CLI.setcli(self.returnto)

        if self.onexit is not None: self.onexit(*args)
    
    def exit(self, *args): self.stop(*args)