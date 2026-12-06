from pathlib import Path
import os

def main(args:list[str], cli):
    dir = Path.cwd()
    arg = ''
    if len(args) > 0:
        for a in args:
            if not a.startswith('-'):
                arg = a
                dir = dir/arg
    if arg == '~':
        os.chdir(cli.get('home'))
    elif Path(dir).is_dir():
        os.chdir(dir)
    else:
        cli.get('out').error(f'Directory \'{arg}\' could not be found')