from termgui import lib

CLIStopException = lib('ui/cli').CLIStopException

ARGS = [['[status]', 'status code (optional)']]

def main(args):
    raise CLIStopException