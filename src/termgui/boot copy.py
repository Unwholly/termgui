from pathlib import Path
import os, shutil, sys

from . import __version__, Env, RU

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
        'bin',
        'lib',
        'mnt',
        'media',
        'root',
        'root/.config',
        'home',
        'usr',
        'usr/bin',
        'usr/lib',
        'usr/local',
        'usr/local/bin',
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

    Env.ROOT = str(app)

    Env.HOME = '/root'

    try:
        Env.loadfromfile(RU.pathabs('~/.profile'))
    except FileNotFoundError:
        with open(RU.pathabs('~/.profile'), 'w') as f: f.close()
    
        Env.HOME = '/root'
        Env.CWD = '/root'
        Env.PATH = '/usr/local/bin:/usr/bin:/bin'
        Env.XDG_DATA_HOME = '~/.local/share'
        Env.XDG_CONFIG_HOME = '~/.config'
    
        Env.export(RU.pathabs('~/.profile'), 'HOME')
        Env.export(RU.pathabs('~/.profile'), 'CWD')
        Env.export(RU.pathabs('~/.profile'), 'PATH')
        Env.export(RU.pathabs('~/.profile'), 'XDG_DATA_HOME')
        Env.export(RU.pathabs('~/.profile'), 'XDG_CONFIG_HOME')

    RU.setcwd(Env.HOME)

    if not '--dev' in sys.argv:
        shutil.copytree(Path(__file__).parent / 'bin', RU.getroot()/'bin', dirs_exist_ok=True)
        shutil.copytree(Path(__file__).parent / 'lib', RU.getroot()/'lib', dirs_exist_ok=True)
    # breakpoint()