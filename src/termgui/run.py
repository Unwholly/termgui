import os
from pathlib import Path
import importlib
import importlib.util
from . import ProgramClosedException, Env
import argparse

class ProgramNotFoundError(Exception): pass

def find(prog:str,home:str):
    # System
    pkg = Path(__file__).parent / 'programs'
    files = os.listdir(pkg)
    fn = f'{prog}.py'
    if prog in files and Path(pkg/prog).is_dir(): return pkg / prog / fn
    elif fn in files: return pkg / fn
    
    # User
    files = os.listdir(f'{home}/programs')
    fn = f'{prog}.py'
    if prog in files and Path(f'{home}/programs/{prog}').is_dir(): return Path.cwd() / 'programs' / prog / fn
    elif fn in files: return Path.cwd() / 'programs' / fn

    raise ProgramNotFoundError(f'program \'{prog}\' not found!')

def _constructparser(p:argparse.ArgumentParse, a:list):
    pass

def run(identifier: str, args: list[str], cli):
    outputop = None
    outputfile = None
    if '>' in args or '>>' in args:
        if '>' in args: outputop = '>'
        if '>>' in args: outputop = '>>'
        outputfile = args[args.index(outputop)+1:][0]
        args = args[:args.index(outputop)]
    
    # Absolute path
    f = find(identifier,Env.home)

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
        Env.terminal.echolines(p.format_help().split('\n'))
    else:
        try:
            parsed = p.parse_args(args)
        except argparse.ArgumentError as e:
            Env.terminal.error(str(e))
        else:
            if parsed.help:
                Env.terminal.echolines(p.format_help().split('\n'))
            else:
                o = prog.main(parsed)
                
                if outputop is not None and outputfile is not None:
                    if isinstance(o, list): o = '\n'.join(o)
                    if (Path(Env.getcwd())/outputfile).is_relative_to(Env.home):
                        match outputop:
                            case '>':
                                with open(Path(Env.getcwd())/outputfile, 'w') as f:
                                    f.write(o)
                            case '>>':
                                with open(Path(Env.getcwd())/outputfile, 'a') as f:
                                    f.write(f'\n{o}')
                    else:
                        Env.terminal.error('Disallowed file location!')
                elif o is not None:
                    if isinstance(o, list):
                        Env.terminal.echolines(o)
                    else:
                        Env.terminal.echo(o)

                # return o