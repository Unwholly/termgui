import sys
import ansicli

class Utils:
    @staticmethod
    def ssw(v='',flush:bool=True):
        sys.stdout.write(v)
        if flush: sys.stdout.flush()

    @staticmethod
    def clrscreen(): Utils.ssw(ansicli.Erase.ERSCREEN)