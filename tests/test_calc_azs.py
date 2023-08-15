import pytest

from subnetcalc.core import Subnetcalc

## Scenarios: layers
##
## GIVEN
##   - a specfic 'region'
## WHERE
##   - each layer may have a different number of 'azs'
## THEN
##   - return one list defined by 'max' value of 'azs' from all layers


def generate_cfg(region, az0=None, az1=None):
    cfg = {
     'cidr': '10.100.0.0/16',
     'region': 'us-east-1',
     'subnets': [{'layer': '0', 'name': 'layer_0', 'netmask': '24', 'azs': '3'},
                 {'layer': '1', 'name': 'layer_1', 'netmask': '24', 'azs': '3'},
                 {'layer': '2', 'name': 'layer_2', 'netmask': '24', 'azs': '3'}]
    }

    # inject provided 'region'
    cfg['region'] = region

    # injects 'net0' and 'net1' from each specific test
    if az0: cfg['subnets'][0]['azs'] = str(az0)
    if az1: cfg['subnets'][1]['azs'] = str(az1)

    return cfg


_params = [('sa-east-1' , 3),
           ('us-east-2' , 4),
           ('us-east-1' , 5),
           ('ap-north-1', 3)]

@pytest.mark.parametrize('region, azs', _params)
def test_azs(region,azs):

    suffix = 'abcdefghijklmnopqrstuvwxyz'
    expect = [ f'{region}{suffix[i]}' for i in range(0, azs) ]

    sub = Subnetcalc(generate_cfg(region,azs))

    assert expect == sub.azs
