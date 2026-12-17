from termgui import lib
import os
from pathlib import Path

RU = lib('runutils')

ARGS = [
    ['[path]=.', 'Path to directory (optional, defaults to current)']
]

def main(args):
    path = args.path

    dir = RU.pathabs(path)

    if dir.is_dir():
        ls = os.listdir(dir)
        toecho = []
        for i in ls:
            if Path(dir/i).is_dir():
                pass
            toecho.append(i)
        return toecho
    else:
        raise Exception(f'Directory \'{path}\' could not be found')