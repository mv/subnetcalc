# tests/__init__.py
#
# Reference:
#   https://docs.python-guide.org/writing/structure/
#   https://docs.pytest.org/en/7.1.x/explanation/goodpractices.html#choosing-a-test-layout-import-rules

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

import subnetcalc

# Test/Debug
#   in the console:
#   $ python3
#   >>> import tests
#   ['/Users/myuser/work/subnetcalc',
#   '',
#   '/usr/local/python/3.11.4_1/lib/python311.zip',
#   '/usr/local/python/3.11.4_1/lib/python3.11',
#   '/usr/local/python/3.11.4_1/lib/python3.11/lib-dynload',
#   '/Users/myuser/work/subnetcalc/.venv/lib/python3.11/site-packages']
#

#from pprint import pp
from pprint import pprint as pp
pp(sys.path)
