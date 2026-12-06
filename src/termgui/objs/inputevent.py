import time

class InputEvent:
    def __init__(self, value=None, object=None):
        self.value=value
        self.object=object
        self.timestamp=time.time_ns()
    
    # def __str__(self): return str(self.value)