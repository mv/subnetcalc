
from subnetcalc.core import Subnetcalc


def generate_cfg(net1, net2, cidr=None):
    cfg = {
     'cidr': '10.100.0.0/16',
     'subnets': [{'layer': '0', 'name': 'layer_0', 'netmask': '24', 'azs': '3'},
                 {'layer': '1', 'name': 'layer_1', 'netmask': '24', 'azs': '3'},
                 {'layer': '2', 'name': 'layer_2', 'netmask': '24', 'azs': '3'}]
    }

    cfg['subnets'][1]['netmask'] = str(net1)
    cfg['subnets'][2]['netmask'] = str(net2)

    if cidr: cfg['cidr'] = cidr

    return cfg

#
# Reference for table testing:
#   Subnets: next layer: move to a smaller subnet
#   https://www.davidc.net/sites/default/subnets/subnets.html?network=10.100.0.0&mask=24&division=31.f4627231
#

def test_subnet_24_to_25():
    sub     = Subnetcalc( generate_cfg(24, 25) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',   '10.100.2.0/24']    # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',   '10.100.5.0/24']    # 'jump' by 1
    expect_2 = ['10.100.6.0/25', '10.100.6.128/25', '10.100.7.0/25']    # 'jump' by 128 in next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_subnet_24_to_26():
    sub     = Subnetcalc( generate_cfg(24, 26) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]    # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]    # 'jump' by 1
    expect_2 = ['10.100.6.0/26', '10.100.6.64/26', '10.100.6.128/26']   # 'jump' by 64 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)


def test_subnet_24_to_27():
    sub     = Subnetcalc( generate_cfg(24, 27) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]   # 'jump' by 1
    expect_2 = ['10.100.6.0/27', '10.100.6.32/27', '10.100.6.64/27']   # 'jump' by 32 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)

def test_subnet_24_to_28():
    sub     = Subnetcalc( generate_cfg(24, 28) )
    layer_1 = sub.subnets[1]['subnets']
    layer_2 = sub.subnets[2]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.3.0/24', '10.100.4.0/24',  '10.100.5.0/24' ]   # 'jump' by 1
    expect_2 = ['10.100.6.0/28', '10.100.6.16/28', '10.100.6.32/28']   # 'jump' by 16 in the next byte, restart at '10.100.3.0'

    assert (layer_1 == expect_1 and layer_2 == expect_2)
