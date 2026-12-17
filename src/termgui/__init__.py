# from .env import Environ
# Env = Environ()
# from .objs import *
from importlib.metadata import version, PackageNotFoundError
# from .exceptions import *
import warnings
import scratchattach as sa
# from .runutils import RU
from .lib import lib

# RU = lib('runutils')

warnings.filterwarnings('ignore', category=sa.LoginDataWarning)

try:
    __version__ = version("termgui")
except PackageNotFoundError:
    __version__ = "unknown"