
import argparse
import subnetcalc


def run():

  ##
  ## CLI args
  ##
  parser = argparse.ArgumentParser(
             prog='subnetcalc',
             description='Calculates VPC subnet ranges.',
             epilog='Example: %(prog)s -f tf  config/vpc-edge.json > vpc-edge.tf'
           )

  # positional
  parser.add_argument("filename", help="config JSON file to be processed")
  # optional arguments
  parser.add_argument("-f", help="output format: text, json or terraform. Default is 'text'", default='text', choices=['text', 'json', 'tf'] )
# parser.add_argument("-c", "--cidr",  help="use given CIDR and overwrites CIDR from config JSON" )
  parser.add_argument("-v", "--verbose", help="verbose output", action="store_true")

  args = parser.parse_args()

  if args.verbose:
    print( '## File   : ', args.filename )
    print( '## Verbose: ', args.verbose )
  else:
    args.verbose = False


  ##
  ## Run
  ##
  sub = subnetcalc.core.subnetcalc(
          filename=args.filename,
          format=args.format,
          verbose=args.verbose
        )

  if args.verbose:
    sub.show_config()

  if args.format == 'json':
    sub.output_json()
  elif args.format == 'tf':
    sub.output_terraform()
  else:
    sub.output_text()
