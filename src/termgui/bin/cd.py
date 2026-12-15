from termgui import RU

ARGS = [
    ['path', 'Path to directory (required)']
]

def main(args):
    path = args.path

    dir = RU.pathabs(path)

    if dir.is_dir():
        RU.setcwd(RU.pathrel(path))
    else:
        RU.error(f'Directory \'{path}\' could not be found')