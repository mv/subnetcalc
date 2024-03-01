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

    self.cidr    = self.cfg.get('cidr', None)  # may be absent
    self.region  = self.cfg['region']
    self.verbose = False

    # Sanity check:
    #   'args == None': executed from tests/ suite
    #   'args != None': executed from cli.py
    if args == None:
      pass
    elif args.cidr != None:
      self.cidr = args.cidr        # Overwrite: use 'cidr' from command-line
    elif args.region != None:
      self.region = args.region    # Overwrite: use 'region' from command-line
    elif args.verbose != None:
      self.verbose = args.verbose  # Debug stuff

    logging.info( f'Using cidr:[{self.cidr}]' )
    logging.info( f'Using region:[{self.region}]' )
    logging.info( f'Using verbose:[{self.verbose}]' )

    # The work: calculate subnets
    self.subnets = self._do_calc()

    # Expand AZs: to be used by TF output
    self.azs = self._do_azs()

    # 'json' as an attributes
    self.json = json.dumps( { 'cidr': self.cidr, 'azs': self.azs, 'subnets': self.subnets } )


  # as str: show simple JSON
  def __str__(self):
    return self.json


  def _do_azs(self):

    # transverse all given 'azs' values and get the greatest from them
    max_azs = max( [ int(s['azs']) for s in self.cfg['subnets'] ] )

    _suf = 'abcdefghijklmnopqrstuvwxyz'
    _azs = [ f'{self.region}{_suf[i]}' for i in range(0, max_azs) ]

    logging.info( f"Region/AZs: '{self.region}'" )
    logging.info( f'Region/AZs:{_azs}' )

    return _azs


  def _do_calc(self):

    results = []

    # Process subnets
    for s in self.cfg['subnets']:

      name   = s['name']
      layer  = int( s['layer'] )
      prefix = int( s['netmask'] )
      qtd    = int( s['azs'] )

      # All prefixes 'divided' by this layer's netmask/prefix
      layer_prefixes = list( ipaddress.ip_network(self.cidr).subnets(new_prefix=prefix) )

      index_curr = 0

      # Format into 'str' before logging
      _prefixes = [ p.compressed for p in layer_prefixes ]
      _log_msg  = ', '.join( _prefixes[0:4] )
      logging.info( f'layer: [{layer}]. ' + '_' * 40 )
      logging.info( f'layer: [{layer}]. Layer_prefx: [{_log_msg}...' )

      # first layer/first time
      if layer == 0:
        # position inside 'prefixes'
        index_curr  = 0
        prefix_prev = prefix
        subnet_next = layer_prefixes[0]
      # end if


      ## 'Operations' between layers:
      ##   - supernet: when the next layer is larger  - prev=/24 and next=/21
      ##   - subnet:   when the next layer is smaller - prev=/21 and next=/24
      ##   - else:     when netmask is the same between layers

      if prefix < prefix_prev:
        logging.info( f'layer: [{layer}]. Oper       : SUPERNET: /{prefix_prev} to /{prefix}' )

        # Larger subnet:
        #   - considers that the previous 'subnet' is fully used to avoid overlap
        #   - move to the next 'supernet' block

        # supernet of last defined 'subnet_next'
        supernet_new = ipaddress.ip_network( subnet_next ).supernet( new_prefix = prefix)
        index_curr   = layer_prefixes.index( supernet_new ) + 1


      elif prefix > prefix_prev:
        logging.info( f'layer: [{layer}]. Oper       : SUBNET: /{prefix_prev} to /{prefix}' )

        # Smaller subnet:
        #   - 'subnet_next': next subnet is placed in a prefix/netmask boundary
        #   - solution: get the same 'subnet_next' under a new prefix/netmask

        # first 'prefix' after last defined 'subnet_next'
        subnet_new = list( ipaddress.ip_network( subnet_next ).subnets(new_prefix=prefix) )[0]
        index_curr = layer_prefixes.index( subnet_new )


      else:
        logging.info( f'layer: [{layer}]. Oper       : SAME NET: /{prefix_prev} to /{prefix}' )

        # Same subnet size:
        #   - 'subnet_next' is the subnet to be used now
        subnet_new = subnet_next
        index_curr = layer_prefixes.index( subnet_new )


      # end if

      logging.info( f'layer: [{layer}]. Index curr : [{index_curr}]' )

      ##
      ## Get subnets for this layer
      ##
      r_begin = index_curr
      r_end   = index_curr + qtd

      layer_subnets = layer_prefixes[r_begin:r_end]  # ranges

      # subnet_next: mark the 'last' subnet of the list to the next iteration
      subnet_next = layer_prefixes[r_end]
      prefix_prev = prefix

      # Compressed: output in 'str' format
      _subs = [ s.compressed for s in layer_subnets ]

      # Logging
      _log_msg = ', '.join(_subs)
      logging.info( f'layer: [{layer}]. Results    : [{_log_msg}]' )
      logging.info( f'layer: [{layer}]. Subnet next: [{subnet_next}]' )

      # Final results for this layer
      results.append( {'layer': str(layer), 'name': name, 'subnets': _subs} )

    # end loop

    return results


  def output_text(self):
    if self.verbose: print('## Results: text\n')

    _output =  "\n## Text output\n"
    _output += f"\ncidr : {self.cidr}\n"

    _output += 'azs  : ['
    _output += '"' + '", "'.join(self.azs)
    _output += '"]\n'

    for sub in self.subnets:
      _output += f"layer: {sub['layer']} - {sub['name']:18} : ["
      _output += '"' + '", "'.join(sub['subnets'])
      _output += '"' + "]\n"
    # end for

    return _output


  def output_terraform(self):
    if self.verbose: print('## Results: terraform\n')

    _output = "\n  ## Terraform output\n"
    _output += f'\n  cidr = "{self.cidr}"\n'

    _output += '  azs  = ['
    _output += '"' + '", "'.join(self.azs)
    _output += '"]\n\n'

    for sub in self.subnets:
      _output += f"  {sub['name']:18} = [ "
      _output += '"' + '", "'.join(sub['subnets'])
      _output += '"' + f" ] # layer {sub['layer']}\n"
    # end for sub

    return _output


  def output_json(self):

    if self.args == None:             # default width
      _width = 80
    elif int(self.args.width) < 40:   # avoid too narrow
      _width = 40
    elif int(self.args.width) > 180:  # avoid too wide
      _width = 180
    else:
      _width = int(self.args.width)

    if self.verbose: print(f'## Results: json. Width: {_width}\n')

    _data = { 'cidr': self.cidr,
              'region': self.region,
              'azs': self.azs,
              'subnets': self.subnets }

    # Use pp to format a dict into a nice text
    _display = pp.pformat( _data, width=_width, sort_dicts=False ) + '\n'

    # dict into json
    _output = _display.replace("'", '"')

    if self.verbose:
      _output += '\n'
      _output += '-' * _width

    return _output
