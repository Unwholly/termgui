import sys
import ansicli

class Utils:
    @staticmethod
    def ssw(v='',flush:bool=True):
        sys.stdout.write(v)
        if flush: sys.stdout.flush()

    @staticmethod
    def clrscreen(): Utils.ssw(ansicli.Erase.ERSCREEN)

    @staticmethod
    def goto(x:int,y:int): return ansicli.Cursor.goto(y+1,x+1)

    @staticmethod
    def valordef(d:dict|list,idx,default):
        try:
            return d[idx]
        except:
            return default