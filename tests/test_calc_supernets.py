
from subnetcalc.core import Subnetcalc

##
## Scenarios: supernets
## GIVEN
##   - layer 0: using default size of /24
##   - layer 1: a smaller layer
## WHERE
##   - a 'supernet' operation moves from a smaller netmask to a larger one
## THEN
##   - layer 2: should match 'assert' correctly at a larger size
##


# my fixture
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
#   Supernets: next layer: move to a larger subnet
#   https://www.davidc.net/sites/default/subnets/subnets.html?network=10.100.0.0&mask=16&division=91.f9e4f40ef9c4e310e43d310
#

def test_supernet_24_to_23():
    sub     = Subnetcalc( _generate_cfg_mask(24, 23) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]  # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]  # 'jump' by 1
    expect_2 = ['10.100.8.0/23', '10.100.10.0/23', '10.100.12.0/23']  # 'jump' by 2, restart at '10.100.8.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_24_to_22():
    sub     = Subnetcalc( _generate_cfg_mask(24, 22) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]  # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]  # 'jump' by 1
    expect_2 = ['10.100.8.0/22', '10.100.12.0/22', '10.100.16.0/22']  # 'jump' by 4, restart at '10.100.8.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_24_to_21():
    sub     = Subnetcalc( _generate_cfg_mask(24, 21) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]  # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]  # 'jump' by 1
    expect_2 = ['10.100.8.0/21', '10.100.16.0/21', '10.100.24.0/21']  # 'jump' by 16, restart at '10.100.8.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_24_to_20():
    sub     = Subnetcalc( _generate_cfg_mask(24, 20) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.3.0/24',  '10.100.4.0/24',  '10.100.5.0/24' ] # 'jump' by 1
    expect_2 = ['10.100.16.0/20', '10.100.32.0/20', '10.100.48.0/20'] # 'jump' by 32, restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)



def test_supernet_23_to_22():
    sub     = Subnetcalc( _generate_cfg_mask(23, 22) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.4.0/23',  '10.100.6.0/23',  '10.100.8.0/23' ] # 'jump' by 2
    expect_2 = ['10.100.12.0/22', '10.100.16.0/22', '10.100.20.0/22'] # 'jump' by 4, restart at '10.100.12.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_23_to_21():
    sub     = Subnetcalc( _generate_cfg_mask(23, 21) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.4.0/23',  '10.100.6.0/23',  '10.100.8.0/23' ] # 'jump' by 2
    expect_2 = ['10.100.16.0/21', '10.100.24.0/21', '10.100.32.0/21'] # 'jump' by 8, restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_23_to_20():
    sub     = Subnetcalc( _generate_cfg_mask(23, 20) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.4.0/23',  '10.100.6.0/23',  '10.100.8.0/23' ] # 'jump' by 2
    expect_2 = ['10.100.16.0/20', '10.100.32.0/20', '10.100.48.0/20'] # 'jump' by 16, restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_supernet_22_to_21():
    sub     = Subnetcalc( _generate_cfg_mask(22, 21) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.4.0/22',  '10.100.8.0/22',  '10.100.12.0/22'] # 'jump' by 4
    expect_2 = ['10.100.24.0/21', '10.100.32.0/21', '10.100.40.0/21'] # 'jump' by 8, restart at '10.100.24.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_22_to_20():
    sub     = Subnetcalc( _generate_cfg_mask(22, 20) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.4.0/22',  '10.100.8.0/22',  '10.100.12.0/22'] # 'jump' by 4
    expect_2 = ['10.100.32.0/20', '10.100.48.0/20', '10.100.64.0/20'] # 'jump' by 16, restart at '10.100.32.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_supernet_21_to_20():
    sub     = Subnetcalc( _generate_cfg_mask(21, 20) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.8.0/21',  '10.100.16.0/21', '10.100.24.0/21'] # 'jump' by 8
    expect_2 = ['10.100.48.0/20', '10.100.64.0/20', '10.100.80.0/20'] # 'jump' by 16, restart at '10.100.32.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_supernet_28_to_20():
    sub     = Subnetcalc( _generate_cfg_mask(28, 20) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.3.0/28',  '10.100.3.16/28', '10.100.3.32/28'] # 'jump' by 16 in next byte, restart at '10.100.3.0'
    expect_2 = ['10.100.16.0/20', '10.100.32.0/20', '10.100.48.0/20'] # 'jump' by 16             , restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_supernet_28_to_20_cidr_1():
    sub     = Subnetcalc( _generate_cfg_mask(28, 20, '10.200.0.0/17') )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.200.0.0/24',  '10.200.1.0/24',  '10.200.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.200.3.0/28',  '10.200.3.16/28', '10.200.3.32/28'] # 'jump' by 16 in next byte, restart at '10.100.3.0'
    expect_2 = ['10.200.16.0/20', '10.200.32.0/20', '10.200.48.0/20'] # 'jump' by 16             , restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_supernet_28_to_20_cidr_2():
    sub     = Subnetcalc( _generate_cfg_mask(28, 20, '10.200.128.0/17') )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.200.128.0/24', '10.200.129.0/24',  '10.200.130.0/24' ] # 'jump' by 1
    expect_1 = ['10.200.131.0/28', '10.200.131.16/28', '10.200.131.32/28'] # 'jump' by 16 in next byte, restart at '10.100.3.0'
    expect_2 = ['10.200.144.0/20', '10.200.160.0/20',  '10.200.176.0/20' ] # 'jump' by 16             , restart at '10.100.16.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)
