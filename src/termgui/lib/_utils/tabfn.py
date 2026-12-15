from pathlib import Path
import os
from termgui import RU, Env

def tabfn(part:str, dir:str, n:int):
    splitpart = part.split(' ')
    actualpart = splitpart.pop()
    otherpart = ' '.join(splitpart)
    if otherpart.strip() != '': otherpart += ' '
    items = os.listdir(RU.pathabs(dir))
    startswith = [f'{otherpart}{i}' for i in items if i.startswith(actualpart)]
    startswith.sort()
    startswith.append(part)

    return startswith[n%len(startswith)]
    # else: return min(startswith, key=len)