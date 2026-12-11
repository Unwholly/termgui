from pathlib import Path
import os
from termgui import Env

ARGS = [
    ['[path]', 'Path to directory (optional, defaults to current)']
]

def main(args):
    path = args.path

    dir = Path(Env.getcwd())
    if path is not None: dir = dir/path
    if path == '~': dir = Path(Env.home)

    if dir.is_dir():
        ls = os.listdir(dir)
        toecho = []
        for i in ls:
            if Path(dir/i).is_dir():
                pass
            toecho.append(i)
        return toecho
    else:
        Env.terminal.error(f'Directory \'{path}\' could not be found')