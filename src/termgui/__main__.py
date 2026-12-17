from pathlib import Path
import os, sys
from .boot import boot
from . import lib
import tarfile

if __name__ == '__main__':
    c = Path.cwd()
    root = boot()
    # print(sys.argv)
    if len(sys.argv) >= 3 and '--install' in sys.argv:
        a = sys.argv[1]
        b = sys.argv[2]
        if a == '--install':
            # print(c)
            os.chdir(c)
            p = Path(b)
            if p.is_file():
                with tarfile.open(p, 'r:gz') as tar:
                    tar.extractall(path=root, filter='data')
    else:
        # if '--dev' in sys.argv:
        #     os.chdir(c)
        # else:
        #     os.chdir(root)
        os.chdir(root)
        lib('boot').boot(root)