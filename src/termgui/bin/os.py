from termgui import lib

Env = lib('env').Env

ARGS = [
    ['(-v, --version)', 'prints the OS version']
]

# dont use
def main(args):
    if args.version:
        return Env.VERSION