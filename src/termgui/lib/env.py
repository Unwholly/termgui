from pathlib import Path
import os

class Environ:
    def __init__(self):
        self.__dict__['vars'] = {}

    def loadfromfile(self, path):
        with open(path, 'r') as f:
            lines = f.read().splitlines()

            for l in lines:
                var,val = l.split('=')
                # if ':' in val: val = val.split(':')
                self.vars[var] = val

            f.close()

    def loaduser(self, name):
        self.loadfromfile(name)
    
    def aslist(self, value)->list:
        return value.split(':')
    
    def isset(self, name)->boolean: return name in self.vars

    def export(self, path, name):
        with open(path, 'r') as f:
            lines = f.read().splitlines()
            f.close()
        
        with open(path, 'w') as f:
            vars = {}
            
            if ''.join(lines).strip() != '':
                for l in lines:
                    var,val = l.split('=')
                    # if ':' in val: val = val.split(':')
                    vars[var] = val
            
            vars[name] = self.vars[name]

            l = [f'{k}={v}\n' for k,v in vars.items()]
            f.writelines(l)

            f.close()

    def __getattr__(self, name):
        # if name in self.__dict__['vars']: return self.__dict__['vars'][name]
        if name in self.vars: return self.vars[name]
        else: raise AttributeError
    
    def __setattr__(self, name, value):
        # breakpoint()
        self.__dict__['vars'][name] = value

Env = Environ()