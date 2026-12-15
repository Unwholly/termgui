from pathlib import Path
import os
from termgui import Env

ARGS = [
    ['(-v, --version)', 'prints the OS version']
]

def main(args):
    if args.version:
        return Env.version