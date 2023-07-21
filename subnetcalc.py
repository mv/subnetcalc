#!/usr/bin/env python3
#
# Subnets by different layer size
#
# Usage:
#   ./subnetcalc.py -h
#   ./subnetcalc.py examples/default.json -f tf
#   ./subnetcalc.py examples/default.json -f tf -v
#

import subnetcalc


if __name__ == '__main__':
  subnetcalc.cli.run()
