from pathlib import Path
import os

def main(args:list[str], cli):
    c = args[0]
    match c:
        case 'list'|'-l':
            pkgs = os.scandir(Path(cli.get('home'))/'programs')
            for p in pkgs:
                cli.get('out').echo(os.path.splitext(p.name)[0])
        case 'install':
            pkgname = args[1]
            cli.get('out').echo(cli.get('version'))
        case 'update':
            pass
        case 'remove':
            pass