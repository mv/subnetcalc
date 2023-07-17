#!/usr/bin/env python3
#
# Subnets by different layer size
#
# Reference:
#   https://docs.python.org/3/howto/ipaddress.html#ipaddress-howto
#   https://docs.python.org/3/library/ipaddress.html
#

import sys
from subnetcalc import subnets


def run(filename):
  data = get_config(filename)
  show_config(data)
  do_subnets(data)
  print()

if __name__ == '__main__':

  print( 'Argv: ', sys.argv )
# subnets.run( sys.argv[1] )

  sys.argv.pop(0)       # remove first
  for arg in sys.argv:  # all remaining files
    subnets.run( arg )
