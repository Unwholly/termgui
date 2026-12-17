import sys
import ansicli
import shutil

class Utils:
    lastpos = (0,0)
    @staticmethod
    def ssw(v='',flush:bool=True):
        sys.stdout.write(v)
        if flush: sys.stdout.flush()

    @staticmethod
    def clrscreen(): Utils.ssw(ansicli.Erase.ERSCREEN)

    @staticmethod
    def goto(x:int,y:int):
        lastpos = (x,y)
        return ansicli.Cursor.goto(y+1,x+1)

    @staticmethod
    def valordef(d:dict|list,idx,default):
        try:
            return d[idx]
        except:
            return default
    
    @staticmethod
    def width()->int: return shutil.get_terminal_size().columns
    @staticmethod
    def height()->int: return shutil.get_terminal_size().lines
    @staticmethod
    def getw()->int: return shutil.get_terminal_size().columns
    @staticmethod
    def geth()->int: return shutil.get_terminal_size().lines
    @staticmethod
    def gethsemane()->int: return shutil.get_terminal_size().lines