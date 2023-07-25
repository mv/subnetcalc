#
# Subnets by different layer size
#
# Reference:
#   https://docs.python.org/3/howto/ipaddress.html#ipaddress-howto
#   https://docs.python.org/3/library/ipaddress.html
#

import json
import ipaddress

from pprint import pp


class Subnetcalc:

  def __init__ (self, filename, args=None):
    self.filename = filename
    self.args     = args

    # 'debug' stuff
    if args.verbose == None:
      self.verbose = False
    else:
      self.verbose = args.verbose

    #
    # Part 1: Populate cfg
    #
    self.cfg = self.get_config()

    #
    # Part 2: Calculate subnets
    #
    if args.cidr == None:
      self.cidr = self.cfg['cidr']   # Default: use from config.json
    else:
      self.cidr = args.cidr          # Overwrite: use from command-line

    self.subnets = self.do_subnets()

    # 'json' as an attributes
    self.json = json.dumps( { 'cidr': self.cidr, 'subnets': self.subnets } )


  # as str: show simple JSON
  def __str__(self):
    return self.json


  def get_config(self):
    if self.verbose: print('## get_config')

    _data = json.load( open(self.filename) )
    return _data


  def show_config(self):
    if self.verbose: print('## show_config')

    print( 'cidr:', self.cfg['cidr'] )
    for s in self.cfg['subnets']:
      print('subnet:', s)

    print()
    return


  def do_subnets(self):
    if self.verbose: print('## do it')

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

        # supernet of last defined 'subnet_end'
        supernet   = ipaddress.ip_network( subnet_end ).supernet( new_prefix = prefix)
        # use next
        prefix_pos = prefixes.index( supernet ) + 1
     #  print( 'Supernet:', supernet )
     #  print( 'Supernet index:', supernet_index )

      # Smaller subnet:
      #   - 'subnet_end': next subnet is placed in a prefix/netmask boundary
      #   - solution: get the same 'subnet_end' under a new prefix/netmask
      elif prefix > prefix_prev:

        # first 'prefix' after last defined 'subnet_end'
        subnet_new = list( ipaddress.ip_network( subnet_end ).subnets(new_prefix=prefix) )[0]
        prefix_pos = prefixes.index( subnet_new )

      # Same subnet size:
      #   - 'subnet_end' is the proper next subnet
      else:
        prefix_pos = prefixes.index( subnet_end )


      # Get subnets by range
      r_begin = prefix_pos
      r_end   = r_begin + qtd
      subnets = prefixes[r_begin:r_end]

      # subnet_end: mark the 'last' subnet of the list to the next iteration
      subnet_end = prefixes[r_end]
    # print( f'End  : {subnet_end}' )

      # Compressed: output in 'str' format
      subs = []
      for s in subnets: subs.append( s.compressed )
      results.append( {'layer': layer, 'name': name, 'subnets': subs} )

    # end loop

    return results


  def output_text(self):
    if self.verbose: print('## Results: text\n')

    print( f"cidr : {self.cidr}" )
    for s in self.subnets:
      print( f"layer: {s['layer']} - {s['name']:18} = ", s['subnets'])

    print()
    return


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

    print(_output)
    return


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
    pp( _data, width=_width )

    if self.verbose: print('-' * _width)

    return
