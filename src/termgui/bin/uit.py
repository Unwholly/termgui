from termgui import RequiresProcessException, lib
# from termgui import RU, Env, RequiresProcessException, CLI

ARGS = []

Console = lib('ui/console').Console


def main(args):
    # CLI = lib('ui').CLI
    CLI = lib('ui/cli').CLI
    cli = CLI.getcli()
    breakpoint()
    RequiresProcessException(cli)

    cli.exit()