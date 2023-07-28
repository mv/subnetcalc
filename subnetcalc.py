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
import subnetcalc


def main():
  myargs = sys.argv[1:] # remove '0'
  subnetcalc.cli.run(myargs)
  return 0

# https://docs.python.org/3/library/__main__.html#packaging-considerations
if __name__ == '__main__':
  sys.exit( main() )
