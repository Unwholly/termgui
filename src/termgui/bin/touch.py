from termgui import lib

RU = lib('runutils')

ARGS = [['file', 'file to create/update']]

def main(args):
    file = args.file
    path = RU.pathabs(file)
    
    try:
        with open(path, 'x') as f: f.close()
    except FileExistsError:
        with open(path, 'r') as f: f.close()