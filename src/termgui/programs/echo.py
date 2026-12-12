from pathlib import Path
import os

ARGS = [['text', 'thing to echo']]

def main(args):
    v = args.text

    if v.startswith('"') and v.endswith('"'): v = v[1:-1]
    
    return v