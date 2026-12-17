from termgui import lib

RU = lib('runutils')

ARGS = [
    ['path', 'Path to directory (required)']
]

def main(args):
    path = args.path

    dir = RU.pathabs(path)

    if dir.is_dir():
        RU.setcwd(RU.pathrel(path))
    else:
        raise Exception(f'Directory \'{path}\' could not be found')