from pathlib import Path
import os, shutil, sys

from . import __version__

def boot():
    print(f'Booting termgui v{__version__}')
    p = Path.home()
    if os.name == 'nt':
        p = p / 'Appdata/Local'
    elif os.name == 'posix':
        p  = p / '.local/share'
    
    os.chdir(p)

    app = p / 'termgui'

    os.chdir(app)

    return app