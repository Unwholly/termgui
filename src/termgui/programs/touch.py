from pathlib import Path
import os
from termgui import Env

ARGS = [['file', 'file to create/update']]

def main(args):
    file = args.file
    path = Path.cwd()/file
    
    try:
        with open(path, 'x') as f: f.close()
    except FileExistsError:
        with open(path, 'r') as f: f.close()