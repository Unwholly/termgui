from .objs import *
from importlib.metadata import version, PackageNotFoundError
from .exceptions import *

try:
    __version__ = version("termgui")
except PackageNotFoundError:
    __version__ = "unknown"