from termgui.objs import *
from pathlib import Path
import os

def main(args:list[str], env):
    dir = Path.cwd()
    if len(args) > 0:
        for a in args:
            if not a.startswith('-'):
                dir = dir/a
    
    ls = os.listdir(dir)
    for i in ls:
        if Path(dir/i).is_dir():
            pass
        print(i)