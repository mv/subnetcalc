# Subnetcalc

A command line utility to calculate VPC subnets organized in layers of different sizes.

## Usage

    ## Example 1
    $ subnetcalc examples/default.json
    ## get_config
    cidr: 10.100.0.0/16
    subnet: {'layer': '0', 'name': 'public_subnets', 'netmask': '24', 'azs': '3'}
    subnet: {'layer': '1', 'name': 'private_subnets', 'netmask': '24', 'azs': '3'}
    subnet: {'layer': '2', 'name': 'database_subnets', 'netmask': '24', 'azs': '3'}
    ## run
    layer: 0 - public_subnets     =  ['10.100.0.0/24', '10.100.1.0/24', '10.100.2.0/24']
    layer: 1 - private_subnets    =  ['10.100.3.0/24', '10.100.4.0/24', '10.100.5.0/24']
    layer: 2 - database_subnets   =  ['10.100.6.0/24', '10.100.7.0/24', '10.100.8.0/24']


    $ cat examples/default.json
      {
        "cidr": "10.100.0.0/16" ,
        "subnets": [
          { "layer": "0", "name": "public_subnets",   "netmask": "24", "azs": "3" },
          { "layer": "1", "name": "private_subnets",  "netmask": "24", "azs": "3" },
          { "layer": "2", "name": "database_subnets", "netmask": "24", "azs": "3" }
        ]
      }


    ## Example 2
    $ subnetcalc examples/example-1.json
    ## get_config
    cidr: 10.100.128.0/18
    subnet: {'layer': '0', 'name': 'public_subnets', 'netmask': '24', 'azs': '3'}
    subnet: {'layer': '1', 'name': 'private_subnets', 'netmask': '21', 'azs': '3'}
    subnet: {'layer': '2', 'name': 'database_subnets', 'netmask': '24', 'azs': '3'}
    subnet: {'layer': '3', 'name': 'tgw_attach_subnets', 'netmask': '28', 'azs': '3'}
    ## run
    layer: 0 - public_subnets     =  ['10.100.128.0/24', '10.100.129.0/24', '10.100.130.0/24']
    layer: 1 - private_subnets    =  ['10.100.136.0/21', '10.100.144.0/21', '10.100.152.0/21']
    layer: 2 - database_subnets   =  ['10.100.160.0/24', '10.100.161.0/24', '10.100.162.0/24']
    layer: 3 - tgw_attach_subnets =  ['10.100.163.0/28', '10.100.163.16/28', '10.100.163.32/28']



    $ cat examples/example-1.json
      {
        "cidr": "10.100.128.0/18" ,
        "subnets": [
          { "name": "public_subnets",     "netmask": "24", "azs": "3", "layer": "0" },
          { "name": "private_subnets",    "netmask": "21", "azs": "3", "layer": "1" },
          { "name": "database_subnets",   "netmask": "24", "azs": "3", "layer": "2" },
          { "name": "tgw_attach_subnets", "netmask": "28", "azs": "3", "layer": "3" }
        ]
      }
