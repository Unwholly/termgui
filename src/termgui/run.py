import os
from pathlib import Path
import importlib
import importlib.util

class ProgramNotFoundError(Exception): pass

# ai or wtvr
def loadprograms():
    subdir = 'programs'
    program_dir = Path.cwd() / subdir
    programs = {}

    for file in program_dir.glob("*.py"):
        if file.name == "__init__.py":
            continue
        
        mod = importlib.import_module(f"{subdir}.{file.stem}")
        programs[file.stem] = mod
    
    return programs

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
    # print(loadprograms())
    
    # Absolute path
    f = find(identifier,cli.get('home'))
    # print(str(f))

    # spec = importlib.util.spec_from_file_location(identifier, str(f/f'{identifier}.py'))
    spec = importlib.util.spec_from_file_location(identifier, str(f))
    prog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prog)

    prog.main(args,cli)