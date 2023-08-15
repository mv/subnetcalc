
from subnetcalc.core import Subnetcalc

## Scenarios: layers
##
## GIVEN
##   - 2 successive layers of same size
## WHERE
##   - layer_xx_0: first layer
##   - layer_xx_1: second layer
## THEN
##   - second layer must continue in the same size
##     from the last subnet of first layer


def generate_cfg(net0, net1, cidr=None):
    cfg = {
     'cidr': '10.100.0.0/16',
     'region': 'us-east-1',
     'subnets': [{'layer': '0', 'name': 'layer_0', 'netmask': '24', 'azs': '3'},
                 {'layer': '1', 'name': 'layer_1', 'netmask': '24', 'azs': '3'}]
    }

    # injects 'net0' and 'net1' from each specific test
    cfg['subnets'][0]['netmask'] = str(net0)
    cfg['subnets'][1]['netmask'] = str(net1)

    # inject 'cidr' if provided
    if cidr: cfg['cidr'] = cidr

    return cfg


def test_layer_24_0():
    sub    = Subnetcalc( generate_cfg(24, 24) )
    result = sub.subnets[0]['subnets']
    expect = ['10.100.0.0/24', '10.100.1.0/24', '10.100.2.0/24']

    assert result == expect

def test_layer_24_1():
    sub    = Subnetcalc( generate_cfg(24, 24) )
    result = sub.subnets[1]['subnets']
    expect = ['10.100.3.0/24', '10.100.4.0/24', '10.100.5.0/24']

    assert result == expect


def test_layer_25_0():
    sub    = Subnetcalc( generate_cfg(25, 25) )
    result = sub.subnets[0]['subnets']
    expect = ['10.100.0.0/25', '10.100.0.128/25', '10.100.1.0/25']

    assert result == expect

def test_layer_25_1():
    sub    = Subnetcalc( generate_cfg(25, 25) )
    result = sub.subnets[1]['subnets']
    expect = ['10.100.1.128/25', '10.100.2.0/25', '10.100.2.128/25']

    assert result == expect


def test_layer_26_0():
    sub    = Subnetcalc( generate_cfg(26, 26) )
    result = sub.subnets[0]['subnets']
    expect = ['10.100.0.0/26', '10.100.0.64/26', '10.100.0.128/26']

    assert result == expect

def test_layer_26_1():
    sub    = Subnetcalc( generate_cfg(26, 26) )
    result = sub.subnets[1]['subnets']
    expect = ['10.100.0.192/26', '10.100.1.0/26', '10.100.1.64/26']

    assert result == expect


def test_layer_27_0():
    sub    = Subnetcalc( generate_cfg(27, 27) )
    result = sub.subnets[0]['subnets']
    expect = ['10.100.0.0/27', '10.100.0.32/27', '10.100.0.64/27']

    assert result == expect

def test_layer_27_1():
    sub    = Subnetcalc( generate_cfg(27, 27) )
    result = sub.subnets[1]['subnets']
    expect = ['10.100.0.96/27', '10.100.0.128/27', '10.100.0.160/27']

    assert result == expect


def test_layer_28_0():
    sub    = Subnetcalc( generate_cfg(28, 28) )
    result = sub.subnets[0]['subnets']
    expect = ['10.100.0.0/28', '10.100.0.16/28', '10.100.0.32/28']

    assert result == expect

def test_layer_28_1():
    sub    = Subnetcalc( generate_cfg(28, 28) )
    result = sub.subnets[1]['subnets']
    expect = ['10.100.0.48/28', '10.100.0.64/28', '10.100.0.80/28']

    assert result == expect
