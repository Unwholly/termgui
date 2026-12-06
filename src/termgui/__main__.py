from pathlib import Path
import os

from .parsecmd import parse
from .boot import boot
from .run import run

if __name__ == '__main__':
    boot()
    home = Path.cwd()
    til = len(str(home))
    cwd = str(Path.cwd())[til:]

    env = {
        'home': home,
        'cwd': cwd
    }

    while True:
        inp = input(f'~{cwd.replace('\\', '/')} $ ')
        parsed = parse(inp)
        cmd = parsed[0]
        args = parsed[1]
        
        try:
            run(cmd, args, env)
        except Exception as e:
            # raise e
            print(f'ERROR: {e}')
        
        # if Path.cwd() != home: os.chdir(home)

        # prevent escape
        if not Path.cwd().is_relative_to(home):
            os.chdir(home)

        cwd = str(Path.cwd())[til:]

        env['cwd'] = cwd