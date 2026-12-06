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
    
    if arg == '~': dir = Path(cli.get('home'))

    if dir.is_dir():
        ls = os.listdir(dir)
        for i in ls:
            if Path(dir/i).is_dir():
                pass
            cli.get('out').echo(i)
    else:
        cli.get('out').error(f'Directory \'{arg}\' could not be found')