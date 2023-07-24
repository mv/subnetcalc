#
# Default library: argparse
#
# Reference:
#   https://docs.python.org/3/howto/argparse.html#argparse-tutorial
#   https://docs.python.org/3/library/argparse.html
#

import argparse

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
  #arser.add_argument("-c", "--cidr",  help="use given CIDR and overwrites CIDR from config JSON" )
  parser.add_argument("-f",              help="output format: text, json or terraform. Default is 'text'", default='text', choices=['text', 'json', 'tf'] )
  parser.add_argument("-v", "--verbose", help="verbose output", action="store_true")
  parser.add_argument("-V", "--version", help="show version",   action="version", version=subnetcalc.__version__)

  args = parser.parse_args()

  ##
  ## Run
  ##
  sub = Subnetcalc(filename=args.filename, verbose=args.verbose)

  # Verbose stuff
  if args.verbose:
    print( '## File   : ', args.filename )
    print( '## Verbose: ', args.verbose )
    sub.show_config()

  # Output
  if args.f == 'json': sub.output_json()
  elif args.f == 'tf': sub.output_terraform()
  else:                sub.output_text()
