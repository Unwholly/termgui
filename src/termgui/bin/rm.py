from termgui import lib
from pathlib import Path

RU = lib('runutils')
Env = lib('env').Env

ARGS = [['file', 'file to remove']]

def main(args):
    file = args.file
    path = RU.pathabs(file)
    
    if Path(file).is_file():
        path.unlink()
    else:
        Env.terminal.error(f'File \'{file}\' could not be found')