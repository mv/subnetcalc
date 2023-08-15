
from subnetcalc.core import Subnetcalc

cfg = {
 'cidr': '10.100.0.0/16',
 'region': 'us-east-1',
 'subnets': [{'layer': '0', 'name': 'public_subnets',   'netmask': '24', 'azs': '3'},
             {'layer': '1', 'name': 'private_subnets',  'netmask': '24', 'azs': '3'},
             {'layer': '2', 'name': 'database_subnets', 'netmask': '24', 'azs': '3'}
]}

## GIVEN a config 'cfg'
## WHERE 'sub' is created as an obj
## THEN  'sub' properties must be properly set
## AND   'sub' outputs must be properly printed
sub = Subnetcalc(cfg)


def test_obj_cidr_is_defined():
    assert sub.cidr == '10.100.0.0/16'

def test_obj_region_is_defined():
    assert sub.region == 'us-east-1'

def test_obj_cfg_is_dict():
    assert type(sub.cfg) is dict

def test_obj_azs_is_list():
    assert sub.azs ==  ['us-east-1a', 'us-east-1b', 'us-east-1c']

def test_obj_subnets_is_list():
    assert type(sub.subnets) is list

def test_obj_json_is_valid():
    import json
    _json = json.loads(sub.json)         # str  to dict
    assert sub.json == json.dumps(_json) # dict to str

def test_obj_str():
    var = str(sub)
    assert type(var) is str


def test_obj_output_tf():
    expect = """
  ## Terraform output

  cidr = "10.100.0.0/16"
  azs  = ["us-east-1a", "us-east-1b", "us-east-1c"]

  public_subnets     = [ "10.100.0.0/24", "10.100.1.0/24", "10.100.2.0/24" ] # layer 0
  private_subnets    = [ "10.100.3.0/24", "10.100.4.0/24", "10.100.5.0/24" ] # layer 1
  database_subnets   = [ "10.100.6.0/24", "10.100.7.0/24", "10.100.8.0/24" ] # layer 2
"""
    sub = Subnetcalc(cfg)
    out = sub.output_terraform()

    assert expect == out


def test_obj_output_text():
    expect = """
## Text output

cidr : 10.100.0.0/16
azs  : ["us-east-1a", "us-east-1b", "us-east-1c"]
layer: 0 - public_subnets     : ["10.100.0.0/24", "10.100.1.0/24", "10.100.2.0/24"]
layer: 1 - private_subnets    : ["10.100.3.0/24", "10.100.4.0/24", "10.100.5.0/24"]
layer: 2 - database_subnets   : ["10.100.6.0/24", "10.100.7.0/24", "10.100.8.0/24"]
"""
    sub = Subnetcalc(cfg)
    out = sub.output_text()

    assert expect == out


def test_obj_output_json():
    expect = """\
{'cidr': '10.100.0.0/16',
 'region': 'us-east-1',
 'azs': ['us-east-1a', 'us-east-1b', 'us-east-1c'],
 'subnets': [{'layer': '0',
              'name': 'public_subnets',
              'subnets': ['10.100.0.0/24', '10.100.1.0/24', '10.100.2.0/24']},
             {'layer': '1',
              'name': 'private_subnets',
              'subnets': ['10.100.3.0/24', '10.100.4.0/24', '10.100.5.0/24']},
             {'layer': '2',
              'name': 'database_subnets',
              'subnets': ['10.100.6.0/24', '10.100.7.0/24', '10.100.8.0/24']}]}
"""
    sub = Subnetcalc(cfg)
    out = sub.output_json()

    assert  expect == out
