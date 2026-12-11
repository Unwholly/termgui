from .objs import *
from importlib.metadata import version, PackageNotFoundError
from .exceptions import *
import warnings
import scratchattach as sa
from .env import Env
from .args import Args

warnings.filterwarnings('ignore', category=sa.LoginDataWarning)

try:
    __version__ = version("termgui")
except PackageNotFoundError:
    __version__ = "unknown"