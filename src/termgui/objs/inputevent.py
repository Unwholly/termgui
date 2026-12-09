import time

class InputEvent:
    def __init__(self, value=None, object=None, key=None):
        self.value=value
        self.object=object
        self.timestamp=time.time_ns()
        self.key=key
    
    # def __str__(self): return str(self.value)