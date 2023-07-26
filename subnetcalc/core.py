#
# Subnets by different layer size
#
# Reference:
#   https://docs.python.org/3/howto/ipaddress.html#ipaddress-howto
#   https://docs.python.org/3/library/ipaddress.html
#

import json
import ipaddress
import logging
import pprint as pp



class Subnetcalc:

  def __init__ (self, cfg, args=None):
    self.cfg  = cfg
    self.args = args

    self.cidr    = self.cfg['cidr']
    self.verbose = False

    # Sanity check:
    #   'args == None': executed from tests/ suite
    #   'args != None': executed from cli.py
    if args == None:
      pass
    elif args.cidr != None:
      self.cidr = args.cidr        # Overwrite: use 'cidr' from command-line
    elif args.verbose != None:
      self.verbose = args.verbose  # Debug stuff

    logging.info( f'Using cidr:[{self.cidr}]' )
    logging.info( f'Using verbose:[{self.verbose}]' )

    # The work: calculate subnets
    self.subnets = self.do_subnets()

    # 'json' as an attributes
    self.json = json.dumps( { 'cidr': self.cidr, 'subnets': self.subnets } )


  # as str: show simple JSON
  def __str__(self):
    return self.json


  def do_subnets(self):

    results = []

    # Process subnets
    for s in self.cfg['subnets']:

      name   = s['name']
      prefix = int( s['netmask'] )
      qtd    = int( s['azs'] )
      layer  = int( s['layer'] )

      # All possible subnets by this layer's netmask/prefix
      prefixes = list( ipaddress.ip_network(self.cidr).subnets(new_prefix=prefix) )

      # position inside 'prefixes'
      prefix_pos = 0

      # First subnet for this layer
      if layer == 0:
        # first layer
        prefix_pos  = 0
        prefix_prev = prefix
        subnet_end  = prefixes[0]

      else:
        # all other layers
        prefix_prev = int( self.cfg['subnets'][ layer-1 ]['netmask'] )

      ## Verify boundaries between layers:
      ##   - supernet: when the next layer is larger  - prev=/24 and next=/21
      ##   - subnet:   when the next layer is smaller - prev=/21 and next=/24
      ##   - else:     when netmask is the same between layers

      # Larger subnet:
      #   - considers that the previous 'subnet' is fully used to avoid overlap
      #   - move to the next 'supernet' block
      if prefix < prefix_prev:

        logging.info( f'layer: [{layer}]. Prefix: SUPERNET' )

        # supernet of last defined 'subnet_end'
        supernet   = ipaddress.ip_network( subnet_end ).supernet( new_prefix = prefix)
        # use next
        prefix_pos = prefixes.index( supernet ) + 1


      # Smaller subnet:
      #   - 'subnet_end': next subnet is placed in a prefix/netmask boundary
      #   - solution: get the same 'subnet_end' under a new prefix/netmask
      elif prefix > prefix_prev:

        logging.info( f'layer: [{layer}]. Prefix: SUBNET' )

        # first 'prefix' after last defined 'subnet_end'
        subnet_new = list( ipaddress.ip_network( subnet_end ).subnets(new_prefix=prefix) )[0]
        prefix_pos = prefixes.index( subnet_new )


      # Same subnet size:
      #   - 'subnet_end' is the proper next subnet
      else:

        logging.info( f'layer: [{layer}]. Prefix: SAME NET' )
        prefix_pos = prefixes.index( subnet_end )

      # end if

      logging.info( f'layer: [{layer}]. Subnet prefix: [{prefix}]' )
      logging.info( f'layer: [{layer}]. Subnet pos   : [{prefix_pos}]' )

      # Get subnets by range
      r_begin = prefix_pos
      r_end   = r_begin + qtd
      subnets = prefixes[r_begin:r_end]


      # subnet_end: mark the 'last' subnet of the list to the next iteration
      subnet_end = prefixes[r_end]

      # Compressed: output in 'str' format
      subs = []
      for s in subnets: subs.append( s.compressed )

      results.append( {'layer': str(layer), 'name': name, 'subnets': subs} )

      _res = ', '.join(subs)
      logging.info( f'layer: [{layer}]. Results      : [{_res}]' )
      logging.info( f'layer: [{layer}]. Subnet end   : [{subnet_end}]' )

    # end loop

    return results


  def output_text(self):
    if self.verbose: print('## Results: text\n')

    _output = "\n## Text output\n"
    _output = _output + f"\ncidr : {self.cidr}\n"
    for sub in self.subnets:
      _output = _output + f"layer: {sub['layer']} - {sub['name']:18} : ["
      _sep    = ""
      for addr in sub['subnets']:
        addr    = f'"{addr}"'
        _output = _output + f'{_sep}{addr}'
        _sep    = ", "
      # end for addr
      _output = _output + f"]\n"
    # end for sub

    return _output


  def output_terraform(self):
    if self.verbose: print('## Results: terraform\n')

    _output = "\n  ## Terraform output\n"
    _output =  _output + f'\n  cidr = "{self.cidr}"\n\n'
    for sub in self.subnets:
      _output = _output + f"  {sub['name']:18} = [ "
      _sep    = ""
      for addr in sub['subnets']:
        addr    = f'"{addr}"'
        _output = _output + f'{_sep}{addr:18}'
        _sep    = ", "
      # end for addr
      _output = _output + f" ] # layer {sub['layer']}\n"
    # end for sub

    return _output


  def output_json(self):

    if self.args == None:
      _width = 80
    elif int(self.args.width) < 40:
      _width = 40
    elif int(self.args.width) > 180:
      _width = 180
    else:
      _width = int(self.args.width)

    if self.verbose: print(f'## Results: json. Width: {_width}\n')

    _data = { 'cidr': self.cidr, 'subnets': self.subnets }
    _output = pp.pformat( _data, width=_width )
    _output = _output + '\n'

    if self.verbose:
      _output = _output + '\n'
      _output = _output + '-' * _width

    return _output
