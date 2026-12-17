import os, sys
from pathlib import Path
import importlib
import importlib.util

from termgui import lib
import argparse

Env = lib('env').Env
RU = lib('runutils')
CLI = lib('ui/cli').CLI
Process = lib('ui/process').Process

class ProgramNotFoundError(Exception): pass

def find(prog:str):
    PATH = Env.aslist(Env.PATH)
    # raise Exception(PATH)

    isdev = '--dev' in sys.argv

    for dir in PATH:
        if isdev:
            d = Path(f'{Path(__file__).parent.parent}{dir}')
            # raise ProgramNotFoundError(str([d, dir, Path(__file__)]))
        else:
            d = RU.pathabs(dir)
        if os.path.isdir(d):
            # raise ProgramNotFoundError(d)
            # files = os.listdir(d)
            fn = f'{prog}.py'
            # if fn in files and Path(d/fn).is_file(): return Path(d/fn)
            if Path(d/fn).is_file(): return Path(d/fn)
        
    raise ProgramNotFoundError(f'program \'{prog}\' not found!')

def _constructparser(p:argparse.ArgumentParse, a:list):
    pass

def run(identifier: str, args: list[str]):
    outputop = None
    outputfile = None
    if '>' in args or '>>' in args:
        if '>' in args: outputop = '>'
        if '>>' in args: outputop = '>>'
        outputfile = args[args.index(outputop)+1:][0]
        args = args[:args.index(outputop)]
    
    # Absolute path
    f = find(identifier)

    spec = importlib.util.spec_from_file_location(identifier, str(f))
    prog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prog)

    p = argparse.ArgumentParser(prog=identifier, exit_on_error=False, add_help=False)
    for a in prog.ARGS:
        names = []
        options = {}
        sub = []
        if len(a) > 0:
            namestr = a[0]
        else:
            raise Exception('Missing argument name!')
        
        if len(a) > 1:
            if isinstance(a[1], str):
                options['help'] = a[1]
            else:
                sub = a[2]
        elif len(a) > 2:
            sub = a[2]
        
        if '=' in namestr:
            namestr,options['default'] = namestr.split('=')

        if namestr.startswith('(') and namestr.endswith(')'):
            options['action'] = 'store_true'
            namestr = namestr[1:-1]

        if namestr.startswith('[') and namestr.endswith(']'):
            options['nargs'] = '?'
            namestr = namestr[1:-1]
        names = [n.replace(' ','') for n in namestr.split(',')]

        p.add_argument(*names, **options)
    
    p.add_argument('-h', '--help', action='store_true', help='show this help message')

    if '-h' in args or '--help' in args:
        # Env.terminal.echolines(p.format_help().split('\n'))
        cli = CLI.getcli()
        cli.rethandler = _ret
        cli.ret(outputop, outputfile, p.format_help().split('\n'), None, Env.shell.echolines)
    else:
        try:
            parsed = p.parse_args(args)
        except argparse.ArgumentError as e:
            # Env.terminal.error(str(e))
            cli = CLI.getcli()
            cli.rethandler = _ret
            cli.ret(outputop, outputfile, str(e), None, Env.shell.error)
        else:
            if parsed.help:
                # Env.terminal.echolines(p.format_help().split('\n'))
                cli = CLI.getcli()
                cli.rethandler = _ret
                cli.ret(outputop, outputfile, p.format_help().split('\n'), None, Env.shell.echolines)
            else:
                out = None
                func = None

                cli = CLI.getcli()

                cli.rethandler = _ret

                try:
                    o = prog.main(parsed)
                except Exception as e:
                    if '--no-catch' in sys.argv: raise e
                    o = str(e)
                    func = Env.shell.error

                if o is None and cli.doesret:
                    # Check if ret was used instead
                    # if so, trigger the ret
                    pass
                else:
                    cli.ret(outputop, outputfile, o, out, func)

def _ret(outputop, outputfile, o, out, func):   
    if outputop is not None and outputfile is not None:
        if o is None: o = ''
        if isinstance(o, list): o = '\n'.join(o)
        if (Path(RU.getcwd())/outputfile).is_relative_to(RU.gethome()):
            match outputop:
                case '>':
                    with open(RU.getcwd()/outputfile, 'w') as f:
                        f.write(o)
                case '>>':
                    with open(RU.getcwd()/outputfile, 'a') as f:
                        f.write(f'\n{o}')
        else:
            out = 'Disallowed file location!'
            func = Env.shell.error
    # elif o is program:
    elif o is not None:
        if isinstance(o, list):
            out = o
            func = Env.shell.echolines
        else:
            out = o
            if func is None: func = Env.shell.echo

    proc = CLI.getcli()
    if isinstance(proc, Process): proc.stop(out, func)