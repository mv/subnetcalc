#!/usr/bin/env python3
#
# Subnets by different layer size
#
# Reference:
#   https://docs.python.org/3/howto/ipaddress.html#ipaddress-howto
#   https://docs.python.org/3/library/ipaddress.html
#

import sys
import json
import ipaddress


def get_config(filename):
  print('## get_config')
  data = json.load( open(filename) )
  return data


def show_config(data):
  print( 'cidr:', data['cidr'] )

  for s in data['subnets']:
    print('subnet:', s)


def do_subnets(data):
  print('## run')

  cidr = data['cidr']

  # Process subnets
  for s in data['subnets']:

    name   = s['name']
    prefix = int( s['netmask'] )
    qtd    = int( s['azs'] )
    layer  = int( s['layer'] )

    # All possible subnets by this layer's netmask/prefix
    prefixes = list( ipaddress.ip_network(cidr).subnets(new_prefix=prefix) )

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
      prefix_prev = int( data['subnets'][ layer-1 ]['netmask'] )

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

    # Output
    sub = []
    for s in subnets: sub.append( s.compressed )
    print( f'layer: {layer} - {name:18} = ', sub )

  # end loop

  return # subnets


def run(filename):
  data = get_config(filename)
  show_config(data)
  do_subnets(data)
  print()


if __name__ == '__main__':

  print( 'Argv: ', sys.argv )
# subnets.run( sys.argv[1] )

  sys.argv.pop(0)       # remove first
  for arg in sys.argv:  # all remaining files
    subnets.run( arg )
