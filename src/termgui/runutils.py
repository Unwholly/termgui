from . import Process, RequiresProcessException

class RequiresProcess():
    def __init__(self, p):
        if not isinstance(p, Process):
            raise RequiresProcessException