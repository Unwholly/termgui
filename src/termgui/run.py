import os
from pathlib import Path
import importlib
import importlib.util
from . import ProgramClosedException

class ProgramNotFoundError(Exception): pass

def find(prog:str,home:str):
    # System
    pkg = Path(__file__).parent / 'programs'
    files = os.listdir(pkg)
    fn = f'{prog}.py'
    if prog in files and Path(pkg/prog).is_dir(): return pkg / prog / fn
    elif fn in files: return pkg / fn
    
    # User
    files = os.listdir(f'{home}/programs')
    fn = f'{prog}.py'
    if prog in files and Path(f'{home}/programs/{prog}').is_dir(): return Path.cwd() / 'programs' / prog / fn
    elif fn in files: return Path.cwd() / 'programs' / fn

    raise ProgramNotFoundError(f'program \'{prog}\' not found!')

def run(identifier: str, args: list[str], cli):
    # Absolute path
    f = find(identifier,cli.get('home'))

    spec = importlib.util.spec_from_file_location(identifier, str(f))
    prog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prog)

    prog.main(args,cli)