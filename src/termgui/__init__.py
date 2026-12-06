from .objs import *
from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("termgui")
except PackageNotFoundError:
    __version__ = "unknown"