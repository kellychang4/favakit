
__all__ = [ "__version__", "FAVA" ]

from .fava import FAVA
from importlib.metadata import version, PackageNotFoundError


try:
    __version__ = version("favakit")
except PackageNotFoundError:
    __version__ = "unknown"

