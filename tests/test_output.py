
import subprocess


def test_output_tf():
    expect = b"""
  ## Terraform output

  cidr = "10.100.0.0/16"

  public_subnets     = [ "10.100.0.0/24"   , "10.100.1.0/24"   , "10.100.2.0/24"    ] # layer 0
  private_subnets    = [ "10.100.3.0/24"   , "10.100.4.0/24"   , "10.100.5.0/24"    ] # layer 1
  database_subnets   = [ "10.100.6.0/24"   , "10.100.7.0/24"   , "10.100.8.0/24"    ] # layer 2

"""
    cmd = ['bin/subnetcalc','data/default.json','--output','tf']
    out = subprocess.PIPE
    res = subprocess.run(cmd, stdout=out)

    assert expect == res.stdout



def test_output_text():
    expect = b"""cidr : 10.100.0.0/16
layer: 0 - public_subnets     =  ['10.100.0.0/24', '10.100.1.0/24', '10.100.2.0/24']
layer: 1 - private_subnets    =  ['10.100.3.0/24', '10.100.4.0/24', '10.100.5.0/24']
layer: 2 - database_subnets   =  ['10.100.6.0/24', '10.100.7.0/24', '10.100.8.0/24']

"""
    cmd = ['bin/subnetcalc','data/default.json','--output','text']
    out = subprocess.PIPE
    res = subprocess.run(cmd, stdout=out)

    assert expect == res.stdout



def test_output_json():
    expect = b"""{'cidr': '10.100.0.0/16',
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
    cmd = ['bin/subnetcalc','data/default.json','--output','json']
    out = subprocess.PIPE
    res = subprocess.run(cmd, stdout=out)

    assert  expect == res.stdout
