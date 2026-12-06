from termgui.objs import *
from pathlib import Path
import os

def main(args:list[str], env):
    dir = Path.cwd()
    arg = ''
    if len(args) > 0:
        for a in args:
            if not a.startswith('-'):
                arg = a
                dir = dir/arg
    if arg == '~':
        os.chdir(env.get('home'))
    elif Path(dir).is_dir():
        os.chdir(dir)