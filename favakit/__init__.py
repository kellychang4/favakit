from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("favakit")
except PackageNotFoundError:
    __version__ = "unknown"