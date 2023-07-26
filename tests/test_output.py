
import subprocess

from subnetcalc.core import Subnetcalc


cfg = {
    'cidr': '10.100.0.0/16',
    'subnets': [{'layer': '0', 'name': 'public_subnets',   'netmask': '24', 'azs': '3'},
                {'layer': '1', 'name': 'private_subnets',  'netmask': '24', 'azs': '3'},
                {'layer': '2', 'name': 'database_subnets', 'netmask': '24', 'azs': '3'}]
}

def test_output_tf():
    expect = """
  ## Terraform output

  cidr = "10.100.0.0/16"

  public_subnets     = [ "10.100.0.0/24"   , "10.100.1.0/24"   , "10.100.2.0/24"    ] # layer 0
  private_subnets    = [ "10.100.3.0/24"   , "10.100.4.0/24"   , "10.100.5.0/24"    ] # layer 1
  database_subnets   = [ "10.100.6.0/24"   , "10.100.7.0/24"   , "10.100.8.0/24"    ] # layer 2
"""
    sub = Subnetcalc(cfg)
    out = sub.output_terraform()

    assert expect == out



def test_output_text():
    expect = """
## Text output

cidr : 10.100.0.0/16
layer: 0 - public_subnets     : ["10.100.0.0/24", "10.100.1.0/24", "10.100.2.0/24"]
layer: 1 - private_subnets    : ["10.100.3.0/24", "10.100.4.0/24", "10.100.5.0/24"]
layer: 2 - database_subnets   : ["10.100.6.0/24", "10.100.7.0/24", "10.100.8.0/24"]
"""
    sub = Subnetcalc(cfg)
    out = sub.output_text()

    assert expect == out



def test_output_json():
    expect = """{'cidr': '10.100.0.0/16',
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
