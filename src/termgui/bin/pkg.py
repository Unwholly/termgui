from pathlib import Path
import os
from termgui import RU, Env

ARGS = [
    ['(-l, --list)', 'list installed user packages'],
    ['(-i, --install)', 'install package from net'],
    ['(-r, --remove)', 'uninstall package'],
    ['(-u, --update)', 'update package'],
]

# neeeeed subproccesses bro..

def main(args):
    # Env.terminal.echo(str(args))
    if args.list:
        pkgs = os.scandir(RU.getroot()/'programs')
        r = [os.path.splitext(p.name)[0] for p in pkgs]
        return r
    elif args.install:
        # pkgname = args[1]
        return Env.VERSION
    elif args.update:
        pass
    elif args.remove:
        pass