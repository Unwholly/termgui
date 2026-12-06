from pathlib import Path
import os

def main(args:list[str], cli):
    if '-v' in args:
        cli.get('out').echo(cli.get('version'))