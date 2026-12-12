from pkgutil import extend_path

# A local engine can share this namespace with the installed engines.
__path__ = extend_path(__path__, __name__)

from ._version import version as __version__
from .base import *
