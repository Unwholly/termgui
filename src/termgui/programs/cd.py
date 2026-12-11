from pathlib import Path
import os
from termgui import Env

ARGS = [
    ['path', 'Path to directory (required)']
]

def main(args):
    path = args.path

    dir = Path(Env.getcwd())
    if path is not None: dir = dir/path
    if path == '~': dir = Path(Env.home)

    if Path(dir).is_dir():
        os.chdir(dir)
    else:
        Env.terminal.error(f'Directory \'{path}\' could not be found')