
from subnetcalc.core import Subnetcalc

cfg = {
 'cidr': '10.100.0.0/16',
 'subnets': [{'layer': '0', 'name': 'public_subnets',   'netmask': '24', 'azs': '3'},
             {'layer': '1', 'name': 'private_subnets',  'netmask': '24', 'azs': '3'},
             {'layer': '2', 'name': 'database_subnets', 'netmask': '24', 'azs': '3'}
 ]
}

sub = Subnetcalc(cfg)

def test_obj_cidr_is_defined():
    assert sub.cidr == '10.100.0.0/16'

def test_obj_json_is_valid():
    import json
    _json = json.loads(sub.json)         # str  to dict
    assert sub.json == json.dumps(_json) # dict to str

def test_obj_str():
    var = str(sub)
    assert type(var) is str
