#!/usr/bin/env python3
#
# Subnets by different layer size
#
# Usage:
#   ./subnetcalc.py -h
#   ./subnetcalc.py data/default.json -f tf
#   ./subnetcalc.py data/default.json -f tf -v
#

import sys
import json
import ipaddress


def main():
  myargs = sys.argv[1:] # remove '0'
  subnetcalc.cli.run(myargs)
  return 0


if __name__ == '__main__':

  print( 'Argv: ', sys.argv )
# subnets.run( sys.argv[1] )

  sys.argv.pop(0)       # remove first
  for arg in sys.argv:  # all remaining files
    run( arg )
