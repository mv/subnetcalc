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
    self.subnets = self._do_calc()

    # 'json' as an attributes
    self.json = json.dumps( { 'cidr': self.cidr, 'subnets': self.subnets } )


  # as str: show simple JSON
  def __str__(self):
    return self.json


  def _do_calc(self):

    results = []

    # Process subnets
    for s in self.cfg['subnets']:

      name   = s['name']
      prefix = int( s['netmask'] )
      qtd    = int( s['azs'] )
      layer  = int( s['layer'] )

      # All prefixes 'divided' by this layer's netmask/prefix
      prefixes = list( ipaddress.ip_network(self.cidr).subnets(new_prefix=prefix) )

      # Format into 'str' before logging
      logging.info( f'layer: [{layer}]. ' + '_' * 40 )
      _prefixes = [ p.compressed for p in prefixes ]
      _log_msg  = ', '.join( _prefixes[0:4] )
      logging.info( f'layer: [{layer}]. _all_prefixes: [{_log_msg}...' )

      # position inside 'prefixes'
      prefix_pos = 0

      # first layer
      if layer == 0:
        # First subnet for this layer
        prefix_pos  = 0
        prefix_prev = prefix
        subnet_next = prefixes[0]

      else:
        # all other layers: get previous prefix
        prefix_prev = int( self.cfg['subnets'][ layer-1 ]['netmask'] )

      # end if

      ## Verify boundaries between layers:
      ##   - supernet: when the next layer is larger  - prev=/24 and next=/21
      ##   - subnet:   when the next layer is smaller - prev=/21 and next=/24
      ##   - else:     when netmask is the same between layers

      if prefix < prefix_prev:
        # Larger subnet:
        #   - considers that the previous 'subnet' is fully used to avoid overlap
        #   - move to the next 'supernet' block

        logging.info( f'layer: [{layer}]. Layer        : SUPERNET: /{prefix_prev} to /{prefix}' )

        # supernet of last defined 'subnet_next'
        supernet   = ipaddress.ip_network( subnet_next ).supernet( new_prefix = prefix)
        # use next
        prefix_pos = prefixes.index( supernet ) + 1


      elif prefix > prefix_prev:
        # Smaller subnet:
        #   - 'subnet_next': next subnet is placed in a prefix/netmask boundary
        #   - solution: get the same 'subnet_next' under a new prefix/netmask

        logging.info( f'layer: [{layer}]. Layer        : SUBNET: /{prefix_prev} to /{prefix}' )

        # first 'prefix' after last defined 'subnet_next'
        subnet_new = list( ipaddress.ip_network( subnet_next ).subnets(new_prefix=prefix) )[0]
        prefix_pos = prefixes.index( subnet_new )


      else:
        # Same subnet size:
        #   - 'subnet_next' is the proper next subnet
        logging.info( f'layer: [{layer}]. Layer        : SAME NET: /{prefix_prev} to /{prefix}' )
        prefix_pos = prefixes.index( subnet_next )

      # end if

      logging.info( f'layer: [{layer}]. Prefix pos   : [{prefix_pos}]' )

      # Get subnets by range
      r_begin = prefix_pos
      r_end   = r_begin + qtd
      subnets = prefixes[r_begin:r_end]

      # subnet_next: mark the 'last' subnet of the list to the next iteration
      subnet_next = prefixes[r_end]

      # Compressed: output in 'str' format
      _subs = [ s.compressed for s in subnets ]
      results.append( {'layer': str(layer), 'name': name, 'subnets': _subs} )

      # Logging
      _res = ', '.join(_subs)
      logging.info( f'layer: [{layer}]. Results      : [{_res}]' )
      logging.info( f'layer: [{layer}]. Subnet next  : [{subnet_next}]' )

    # end loop

    return results


  def output_text(self):
    if self.verbose: print('## Results: text\n')

    _output = "\n## Text output\n"
    _output = _output + f"\ncidr : {self.cidr}\n"
    for sub in self.subnets:
      _output = _output + f"layer: {sub['layer']} - {sub['name']:18} : ["
      _result = '", "'.join(sub['subnets'])
      _output = _output + '"' + _result + '"' + "]\n"
    # end for

    return _output


  def output_terraform(self):
    if self.verbose: print('## Results: terraform\n')

    _output = "\n  ## Terraform output\n"
    _output =  _output + f'\n  cidr = "{self.cidr}"\n\n'
    for sub in self.subnets:
      _output = _output + f"  {sub['name']:18} = [ "
      _result = '", "'.join(sub['subnets'])
      _output = _output + '"' + _result + '"' + f" ] # layer {sub['layer']}\n"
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
