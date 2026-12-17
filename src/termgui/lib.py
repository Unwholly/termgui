import importlib, sys, os
# from .run import findlib
from pathlib import Path

class Libs:
    libs = {}

def findlib(prog:str):
    isdev = '--dev' in sys.argv
    dir = '/lib'
    if isdev:
        # HACK
        d = Path(f'{Path(__file__).parent.parent.parent.parent}/termgui-src/src{dir}')
        # raise Exception(d, __file__)
    else:
        # d = RU.pathabs(dir)
        d = Path(f'{Path.cwd()}{dir}')
    if os.path.isdir(d):
        # files = os.listdir(d)
        fn = f'{prog}.py'
        # if fn in files and Path(d/fn).is_file(): return Path(d/fn)
        if Path(d/fn).is_file(): return Path(d/fn)
        
    raise Exception(f'program \'{prog}\' not found!')

def lib(file):
    path = findlib(file)

    if file not in Libs.libs:
        spec = importlib.util.spec_from_file_location(str(Path.stem), str(path))
        prog = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(prog)

        Libs.libs[file] = prog

    return Libs.libs[file]