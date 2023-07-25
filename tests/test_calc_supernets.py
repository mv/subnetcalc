
from subnetcalc.core import Subnetcalc


def generate_cfg(net0, net1, cidr=None):
    cfg = {
     'cidr': '10.100.0.0/16',
     'subnets': [{'layer': '0', 'name': 'layer_0', 'netmask': '24', 'azs': '3'},
                 {'layer': '1', 'name': 'layer_1', 'netmask': '24', 'azs': '3'}]
    }

    cfg['subnets'][0]['netmask'] = str(net0)
    cfg['subnets'][1]['netmask'] = str(net1)

    if cidr: cfg['cidr'] = cidr

    return cfg


def test_supernet_24_to_23():
    sub     = Subnetcalc( generate_cfg(24, 23) )
    layer_0 = sub.subnets[0]['subnets']
    layer_1 = sub.subnets[1]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24', '10.100.2.0/24']    # 'jump' by 1
    expect_1 = ['10.100.4.0/23', '10.100.6.0/23', '10.100.8.0/23']    # 'jump' by 2, restart at '10.100.4.0'

    assert (layer_0 == expect_0 and layer_1 == expect_1)

def test_supernet_24_to_22():
    sub     = Subnetcalc( generate_cfg(24, 22) )
    layer_0 = sub.subnets[0]['subnets']
    layer_1 = sub.subnets[1]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24', '10.100.2.0/24' ]   # 'jump' by 1
    expect_1 = ['10.100.4.0/22', '10.100.8.0/22', '10.100.12.0/22']   # 'jump' by 4, restart at '10.100.4.0'

    assert (layer_0 == expect_0 and layer_1 == expect_1)

def test_supernet_24_to_21():
    sub     = Subnetcalc( generate_cfg(24, 21) )
    layer_0 = sub.subnets[0]['subnets']
    layer_1 = sub.subnets[1]['subnets']

    expect_0 = ['10.100.0.0/24', '10.100.1.0/24',  '10.100.2.0/24' ]  # 'jump' by 1
    expect_1 = ['10.100.8.0/21', '10.100.16.0/21', '10.100.24.0/21']  # 'jump' by 16, restart at '10.100.8.0'

    assert (layer_0 == expect_0 and layer_1 == expect_1)

def test_supernet_24_to_20():
    sub     = Subnetcalc( generate_cfg(24, 20) )
    layer_0 = sub.subnets[0]['subnets']
    layer_1 = sub.subnets[1]['subnets']

    expect_0 = ['10.100.0.0/24',  '10.100.1.0/24',  '10.100.2.0/24' ] # 'jump' by 1
    expect_1 = ['10.100.16.0/20', '10.100.32.0/20', '10.100.48.0/20'] # 'jump' by 32, restart at '10.100.16.0'

    assert (layer_0 == expect_0 and layer_1 == expect_1)
