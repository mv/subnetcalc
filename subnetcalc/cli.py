#
# Default library: argparse
#
# Reference:
#   https://docs.python.org/3/howto/argparse.html#argparse-tutorial
#   https://docs.python.org/3/library/argparse.html
#

import argparse
import json
from pprint import pp

import subnetcalc
from .core import Subnetcalc


def run():
  ##
  ## CLI args
  ##
  parser = argparse.ArgumentParser(
             prog='subnetcalc',
             description='Calculates VPC subnet ranges.',
             epilog='Example: %(prog)s config/vpc-edge.json -f tf > vpc-edge.tf'
           )

  # positional
  parser.add_argument("filename", help="config JSON file to be processed")

  # optional arguments
  parser.add_argument("-c", "--cidr",    help="use given CIDR and overwrites CIDR from config JSON", default=None )
  parser.add_argument("-o", "--output",  help="output format: json, terraform or text. Default is 'json'", default='json', choices=['json', 'tf', 'text'] )
  parser.add_argument("-w", "--width",   help="json width between 40 and 180. Default is 80.", default='80')
  parser.add_argument("-v", "--verbose", help="verbose output", action="store_true")
  parser.add_argument("-V", "--version", help="show version",   action="version", version=subnetcalc.__version__)

  args = parser.parse_args()

  ##
  ## Run
  ##
  sub = Subnetcalc(filename=args.filename, args=args)

  # Part 1: config
  cfg = json.load( open(args.filename) )

  # debug stuff
  if args.verbose:
    print('## File   : ', args.filename )
    print('## Verbose: ', args.verbose )
    print('## Config:')
    pp(cfg, width=120)


  # Part 2: Subnetcalc
  sub = Subnetcalc(cfg, args)

  # Output
  if args.output == 'text': sub.output_text()
  elif args.output == 'tf': sub.output_terraform()
  else:                     sub.output_json()
