import importlib
from .run import findlib
from pathlib import Path

def lib(file):
    path = findlib(file)

    spec = importlib.util.spec_from_file_location(str(Path.stem), str(path))
    prog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prog)

    return prog