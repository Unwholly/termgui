from pathlib import Path
import os
from termgui import RU

ARGS = [
    ['file', 'Path to file (required)']
]

def main(args):
    file = args.file
    
    dir = RU.pathabs(file)
    
    if dir.is_file():
        with open(dir,'r') as f:
            return f.read().splitlines()
    else:
        RU.error(f'File \'{file}\' could not be found')