from pathlib import Path
import os

def main(args:list[str], cli):
    path = Path.cwd()
    arg = ''
    if len(args) > 0:
        for a in args:
            if not a.startswith('-'):
                arg = a
                path = path/arg
    
    if Path(path).is_file():
        with open(path,'r') as f:
            for l in f.read().splitlines():
                cli.get('out').echo(l)
    else:
        cli.get('out').error(f'File \'{arg}\' could not be found')