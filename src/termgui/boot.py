from pathlib import Path
import os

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

    dirs = [
        'programs',
        'data'
    ]

    if not app.is_dir():
        print('No build found')
        print('Creating build...')
        app.mkdir()
    
    for p in dirs:
        if not Path(app / p).is_dir():
            print(f'Creating {p} directory...')
            Path(app / p).mkdir()

    os.chdir(app)