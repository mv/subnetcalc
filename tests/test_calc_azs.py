
from subnetcalc.core import Subnetcalc

## Scenarios: layers
##
## GIVEN
##   - a specfic 'region'
## WHERE
##   - each layer may have a different number of 'azs'
## THEN
##   - calculate max number of 'azs' accordingly


def generate_cfg(region, az0=None, az1=None):
    cfg = {
     'cidr': '10.100.0.0/16',
     'region': 'us-east-1',
     'subnets': [{'layer': '0', 'name': 'layer_0', 'netmask': '24', 'azs': '2'},
                 {'layer': '1', 'name': 'layer_1', 'netmask': '24', 'azs': '3'},
                 {'layer': '2', 'name': 'layer_2', 'netmask': '24', 'azs': '3'}]
    }

    # inject provided 'region'
    cfg['region'] = region

    # injects 'net0' and 'net1' from each specific test
    if az0: cfg['subnets'][0]['azs'] = str(az0)
    if az1: cfg['subnets'][1]['azs'] = str(az1)

    return cfg


def test_az_sa_east_1_3():
    cfg = generate_cfg('sa-east-1', 3, 3)
    sub = Subnetcalc(cfg)

    result = sub.azs
    expect =  ['sa-east-1a', 'sa-east-1b', 'sa-east-1c']

    assert result == expect

def test_az_us_east_2_5():
    cfg = generate_cfg('us-east-2', 3, 5)
    sub = Subnetcalc(cfg)

    result = sub.azs
    expect =  ['us-east-2a', 'us-east-2b', 'us-east-2c', 'us-east-2d', 'us-east-2e' ]

    assert result == expect
