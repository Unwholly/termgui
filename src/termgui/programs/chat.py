from ..objs import Utils, Textarea, String, UIStyle, Textbox, Log, ObjectCollection
from termgui import ProgramClosedException
from datetime import date, datetime
from ansicli import Color, BgColor
from pathlib import Path
import readchar as rc
import os
from termgui.runutils import RequiresProcess

from termgui.programs.net.tcpsegment import TCPSegment
from termgui.programs.net.baseende import BaseEnde
from termgui.programs.net.chatende import ChatEnde
from termgui.programs.net.imginterface import ImgInterface

def main(args:list[str], cli):
    RequiresProcess(cli)

    a1 = args[1]


    match a1:
        case 'connect':
            a2 = int(args[2])
            Utils.clrscreen()

            screen = ObjectCollection(cli)

            prompt = Textbox(screen)

            def exit():
                # nonlocal edit
                nonlocal screen
                
                screen.unlisten()
                # edit.remove()
                screen.hide()

                Utils.clrscreen()
                cli.exit()
            
            editor.bind(rc.key.CTRL_X, exit)
