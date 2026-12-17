from pathlib import Path
import os, sys
from .boot import boot
from . import lib

if __name__ == '__main__':
    boot()
    lib('boot')