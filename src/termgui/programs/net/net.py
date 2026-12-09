from termgui.objs import Utils, CLI, Textarea, String, UIStyle, LineNumbers, ObjectCollection, ObjectGrid
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess

from .baseende import BaseEnde
from .chatende import ChatEnde
from .imginterface import ImgInterface

#packet sniffer / network monitor maybe?
#and utility for sending/recieving data in general...
def main(args:list[str], cli):
    RequiresProcess(cli)

    a1 = args[1]

    match a1:
        case 'connect':
            a2 = int(args[2])
            Utils.clrscreen()

