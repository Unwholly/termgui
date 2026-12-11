from pathlib import Path
import os
from termgui import Env

ARGS = [
    ['file', 'Path to file (required)']
]

def main(args):
    file = args.file
    
    dir = Path(Env.getcwd())/file
    
    if dir.is_file():
        with open(dir,'r') as f:
            return f.read().splitlines()
    else:
        Env.terminal.error(f'File \'{file}\' could not be found')