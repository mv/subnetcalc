#
# https://peps.python.org/pep-0008/#module-level-dunder-names
#
__all__     = []
#_version__ = '0.2.2'
__author__  = '@Mv'


#
# version from 'pyproject.toml' file
import importlib.metadata

__version__ = importlib.metadata.version("subnetcalc")


#
from . import core
from . import cli
