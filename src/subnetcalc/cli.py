#
# Default library: argparse
#
# Reference:
#   https://docs.python.org/3/howto/argparse.html#argparse-tutorial
#   https://docs.python.org/3/library/argparse.html
#

import sys
import argparse
import json
import logging

from pprint import pprint as pp

import subnetcalc
from   .core    import Subnetcalc
from   .logging import log_init


# entrypoint for CLI
def main():
  myargs = sys.argv[1:] # remove '0'/progname
  return run(myargs)


# entrypoint for test/ suite...
def run(myargs=None):
  ##
  ## CLI args
  ##
  parser = argparse.ArgumentParser(
             prog='subnetcalc',
             description='Calculates VPC subnet ranges.',
             epilog='Example: cat data/default.json | %(prog)s -o tf > vpc-default.tf'
           )

  # sys.stdin.isatty():
  #   True: using '-f'
  #   False: using '|'
  # Example:
  #   $ python -c 'import sys; print sys.stdin.isatty()'        # True
  #   $ echo | python -c 'import sys; print sys.stdin.isatty()' # False

# parser.add_argument("filename",         help="config JSON file to be processed", type=argparse.FileType('r'), default=(False if sys.stdin.isatty() else sys.stdin))
# parser.add_argument("filename"        , help="config JSON file to be processed", default=None )
  parser.add_argument("-f", "--filename", help="JSON file to be processed", type=argparse.FileType('r'), default=None )
  parser.add_argument("-c", "--cidr",     help="use given CIDR and overwrites CIDR from config JSON", default=None )
  parser.add_argument("-r", "--region",   help="use given REGION and overwrites REGION from config JSON", default=None )
  parser.add_argument("-o", "--output",   help="output format: json, terraform or text. Default is 'json'", default='json', choices=['json', 'tf', 'text'] )
  parser.add_argument("-w", "--width",    help="json width between 40 and 180. Default is 80.", default='80')
  parser.add_argument("-v", "--verbose",  help="verbose output", action="store_true", default=False)
  parser.add_argument("-V", "--version",  help="show version",   action="version", version=f'%(prog)s v{subnetcalc.__version__}')
  parser.add_argument("-l", "--log",      help="log enable. Default is 'False'", action="store_true", default=False)
  parser.add_argument("-ll","--loglevel", help="log level. Default is 'info'", default='info', choices=['info', 'debug'])

  args = parser.parse_args(myargs)


  ##
  ## Run
  ##
  if args.verbose:
    print('## Verbose: ', args.verbose )
    print('## Logging: ', args.log )


  # Part 1: logging
  log_init(args.log, args.loglevel)
  logging.info('Log: enabled')
# logging.info('myargs:', myargs)


  if args.verbose:
    print('## isatty : ', sys.stdin.isatty() )
    print('## File   : ', args.filename )

  # Part 2: filename
  if   (sys.stdin.isatty()) and (args.filename):                  # no '|'    + filename   : use filename
    logging.info( f'Filename: [{args.filename}]' )
  elif (sys.stdin.isatty() is False) and (args.filename):         # using '|' + filename   : use filename
    logging.info( f'Filename: [{args.filename}]' )
    logging.info("Using STDIN and option '-f|--filename'. Argument '-f' will take precedence.")
  elif (sys.stdin.isatty() is False) and (args.filename is None): # using '|' + no filename: use STDIN
    args.filename = sys.stdin
    logging.info('Filename: [STDIN]')
  else:                                                           # no '|'    + no filename: show usage/help
    logging.info('Filename: [input not given]')
    print( f'\nerror: No input given.\n' )
    parser.print_help()
    return 1


  # Part 3: config
  try:
    cfg = json.loads( args.filename.read() )
  except:
    logging.exception('cfg: [json error]')
    print( f'\nerror: No input given.\n' )
    return 2

  # Part 4: 'cidr' is optional in JSON if CLI option is given
  if  cfg.get('cidr', None) == None \
  and args.cidr == None:
    logging.exception('cidr: no value given')
    print( f'\nerror: cidr: no value given in CLI or in JSON file.\n' )
    return 3


  # verbose stuff
  if args.verbose:
    print('## Config:')
    pp(cfg, width=120)
    print()


  # Part 4: Subnetcalc
  sub = Subnetcalc(cfg, args)

  if args.output == 'text': print(sub.output_text())
  elif args.output == 'tf': print(sub.output_terraform())
  else                    : print(sub.output_json())

  return 0
