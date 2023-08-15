
from subnetcalc.core import Subnetcalc

## Scenarios: subnets
## GIVEN
##   - layer 0: using default size of /24
##   - layer 1: a larger layer
## WHERE
##   - a 'subnet' operation moves from a larger netmask to a smaller one
## THEN
##   - layer 2: should match 'assert' correctly at a smaller size
##


def _generate_cfg_mask(net1, net2, cidr=None):
    cfg = {
     'cidr': '10.100.0.0/16',
     'region': 'us-east-1',
     'subnets': [{'layer': '0', 'name': 'layer_0', 'netmask': '24', 'azs': '3'},
                 {'layer': '1', 'name': 'layer_1', 'netmask': '24', 'azs': '3'},
                 {'layer': '2', 'name': 'layer_2', 'netmask': '24', 'azs': '3'}]
    }

    # injects 'net1' and 'net2' from each specific test
    cfg['subnets'][1]['netmask'] = str(net1)
    cfg['subnets'][2]['netmask'] = str(net2)

    # inject 'cidr' if provided
    if cidr: cfg['cidr'] = cidr

    return cfg

#
# Reference for table testing:
#   Subnets: next layer: move to a smaller subnet
#   https://www.davidc.net/sites/default/subnets/subnets.html?network=10.100.0.0&mask=24&division=31.f4627231
#

def test_subnet_23_to_24():
    sub     = Subnetcalc( _generate_cfg_mask(23, 24) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.4.0/23', '10.100.6.0/23',  '10.100.8.0/23' ]   # 'jump' by 2, restart at '10.100.4.0'
    expect_2 = ['10.100.10.0/24','10.100.11.0/24', '10.100.12.0/24']   # 'jump' by 1, restart at '10.100.10.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_22_to_24():
    sub     = Subnetcalc( _generate_cfg_mask(22, 24) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.4.0/22', '10.100.8.0/22',  '10.100.12.0/22']   # 'jump' by 4, restart at '10.100.4.0'
    expect_2 = ['10.100.16.0/24','10.100.17.0/24', '10.100.18.0/24']   # 'jump' by 1, restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_21_to_24():
    sub     = Subnetcalc( _generate_cfg_mask(21, 24) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.8.0/21', '10.100.16.0/21', '10.100.24.0/21']   # 'jump' by 8, restart at '10.100.8.0'
    expect_2 = ['10.100.32.0/24','10.100.33.0/24', '10.100.34.0/24']   # 'jump' by 1, restart at '10.100.32.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_20_to_24():
    sub     = Subnetcalc( _generate_cfg_mask(20, 24) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.16.0/20','10.100.32.0/20', '10.100.48.0/20']   # 'jump' by 16, restart at '10.100.16.0'
    expect_2 = ['10.100.64.0/24','10.100.65.0/24', '10.100.66.0/24']   # 'jump' by 1,  restart at '10.100.64.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_20_to_28():
    sub     = Subnetcalc( _generate_cfg_mask(20, 28) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24'  ]  # 'jump' by 1
    expect_1 = ['10.100.16.0/20','10.100.32.0/20', '10.100.48.0/20' ]  # 'jump' by 16, restart at '10.100.16.0'
    expect_2 = ['10.100.64.0/28','10.100.64.16/28','10.100.64.32/28']  # 'jump' by 1,  restart at '10.100.64.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)



def test_subnet_24_to_25():
    sub     = Subnetcalc( _generate_cfg_mask(24, 25) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',   '10.100.2.0/24']    # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',   '10.100.5.0/24']    # 'jump' by 1
    expect_2 = ['10.100.6.0/25', '10.100.6.128/25', '10.100.7.0/25']    # 'jump' by 128 in next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_subnet_24_to_26():
    sub     = Subnetcalc( _generate_cfg_mask(24, 26) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]    # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]    # 'jump' by 1
    expect_2 = ['10.100.6.0/26', '10.100.6.64/26', '10.100.6.128/26']   # 'jump' by 64 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_subnet_24_to_27():
    sub     = Subnetcalc( _generate_cfg_mask(24, 27) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]   # 'jump' by 1
    expect_2 = ['10.100.6.0/27', '10.100.6.32/27', '10.100.6.64/27']   # 'jump' by 32 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_24_to_28():
    sub     = Subnetcalc( _generate_cfg_mask(24, 28) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]   # 'jump' by 1
    expect_2 = ['10.100.6.0/28', '10.100.6.16/28', '10.100.6.32/28']   # 'jump' by 16 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_subnet_24_to_28_cidr_1():
    sub     = Subnetcalc( _generate_cfg_mask(24, 28, '10.200.0.0/17') )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.200.0.0/24', '10.200.1.0/24',  '10.200.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.200.3.0/24', '10.200.4.0/24',  '10.200.5.0/24' ]   # 'jump' by 1
    expect_2 = ['10.200.6.0/28', '10.200.6.16/28', '10.200.6.32/28']   # 'jump' by 16 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_24_to_28_cidr_2():
    sub     = Subnetcalc( _generate_cfg_mask(24, 28, '10.200.128.0/17') )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.200.128.0/24', '10.200.128.0/24',  '10.200.130.0/24' ]   # 'jump' by 1
    expect_1 = ['10.200.131.0/24', '10.200.132.0/24',  '10.200.133.0/24' ]   # 'jump' by 1
    expect_2 = ['10.200.134.0/28', '10.200.134.16/28', '10.200.134.32/28']   # 'jump' by 16 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)
