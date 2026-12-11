import argparse

class Args:
    def __init__(self):
        parser = argparse.ArgumentParser()
    
    def add(self, name, **kwargs):
        self.parser.add_argument(name, **kwargs)
    