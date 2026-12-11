from pathlib import Path
import os

class Env:
    # home = None

    @staticmethod
    def getcwd()->Path: return Path.cwd()
    @staticmethod
    def chdir(p): os.chdir(p)

    @staticmethod
    def include(n:str):
        pass        