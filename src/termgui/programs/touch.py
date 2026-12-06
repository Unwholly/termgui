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
    
    with open(path, 'w') as f: f.close()