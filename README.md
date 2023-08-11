# Subnetcalc

A command line utility to calculate VPC subnets organized in layers of different sizes.

[![Codefresh build status]( https://g.codefresh.io/api/badges/pipeline/pismo/Click-n-Create%2Fsubnetcalc?type=cf-1&key=eyJhbGciOiJIUzI1NiJ9.NjAxOTk1NjM1YzUyOWRiZDQzOTNlY2U5.ABCaPDSIUgw4UDE_tYjyLnqsuj85ISwyr1Pjd4jrWEo)]( https://g.codefresh.io/pipelines/edit/new/builds?id=64d66e187626b352b74e7179&pipeline=subnetcalc&projects=Click-n-Create&projectId=64d643f77626b3668d4e70ec)

![CLI example](imgs/subnetcalc.cli.2.png)


In a nutshell:
* Define your `cidr` range to be used in the VPC.
* Organize your desired subnets by `netmask` per amount of AZs.
* Remember: netmask is the size or `prefix` of each subnet.
* Use `layers` to order the sequence of allocation.
* Use `names` in case your are using that Terraform VPC module... ;D


![CLI example explained](imgs/subnetcalc.cli.2.explained.png)


## Installation

Using Python `pip install`:

    ## Download latest version by 'TAG NAME'
    $ gh release --repo pismo/pismo-subnetcalc list

    TITLE            TYPE    TAG NAME  PUBLISHED
    Version: v0.2.0  Latest  v0.2.0    about 6 minutes ago

    $ gh release --repo pismo/pismo-subnetcalc download v0.2.0
    $ pip3 install subnetcalc-0.2.0.tar.gz
    $ subnetcalc -V
    0.2.0


The command `gh` is the GitHub command-line tool and can be installed via `brew`:

    $ brew install gh
    $ gh --version
    gh version 2.32.0 (2023-07-11)
    https://github.com/cli/cli/releases/tag/v2.32.0




## Usage

Depending on the installation `subnetcalc` can be used from the following paths:

    ## Using from the local git clone
    $ bin/subnetcalc -V

    ## Using from installed 'pip'
    $ subnetcalc -V


Help options:

    ## Help

    $ bin/subnetcalc -h
    usage: subnetcalc [-h] [-c CIDR] [-r REGION] [-o {json,tf,text}] [-w WIDTH] [-v] [-V] [-l] [-ll {info,debug}] filename

    Calculates VPC subnet ranges.

    positional arguments:
      filename              config JSON file to be processed

    options:
      -h, --help            show this help message and exit
      -c CIDR, --cidr CIDR  use given CIDR and overwrites CIDR from config JSON
      -r REGION, --region REGION
                            use given REGION and overwrites REGION from config JSON
      -o {json,tf,text}, --output {json,tf,text}
                            output format: json, terraform or text. Default is 'json'
      -w WIDTH, --width WIDTH
                            json width between 40 and 180. Default is 80.
      -v, --verbose         verbose output
      -V, --version         show version
      -l, --log             log enable. Default is 'False'
      -ll {info,debug}, --loglevel {info,debug}
                            log level. Default is 'info'

    Example: subnetcalc config/vpc-edge.json -f tf > vpc-edge.tf


## Examples

### 1. Using four layers

Imagine a VPC with a sequence of 4 layers: Public, Private, DB, TGW attach (24,21,24,28)

    ## Example 1
    $ cat data/example-1.json   # input file: desired subnets by size of netmask
    {
      "cidr": "10.100.128.0/18" ,
      "region": "us-east-2",
      "subnets": [
        { "layer": "0", "name": "public_subnets",     "netmask": "24", "azs": "3" },
        { "layer": "1", "name": "private_subnets",    "netmask": "21", "azs": "3" },
        { "layer": "2", "name": "database_subnets",   "netmask": "24", "azs": "3" },
        { "layer": "3", "name": "tgw_attach_subnets", "netmask": "28", "azs": "3" }
      ]
    }


    $ bin/subnetcalc data/example-1.json     ## default output: json
    {'cidr': '10.100.128.0/18',
     'region': 'us-east-2',
     'azs': ['us-east-2a', 'us-east-2b', 'us-east-2c'],
     'subnets': [{'layer': '0',
                  'name': 'public_subnets',
                  'subnets': ['10.100.128.0/24',
                              '10.100.129.0/24',
                              '10.100.130.0/24']},
                 {'layer': '1',
                  'name': 'private_subnets',
                  'subnets': ['10.100.136.0/21',
                              '10.100.144.0/21',
                              '10.100.152.0/21']},
                 {'layer': '2',
                  'name': 'database_subnets',
                  'subnets': ['10.100.160.0/24',
                              '10.100.161.0/24',
                              '10.100.162.0/24']},
                 {'layer': '3',
                  'name': 'tgw_attach_subnets',
                  'subnets': ['10.100.163.0/28',
                              '10.100.163.16/28',
                              '10.100.163.32/28']}]}


    $ bin/subnetcalc data/example-1.json -o tf   ## Terraform code

      ## Terraform output

      cidr = "10.100.128.0/18"
      azs  = ["us-east-2a", "us-east-2b", "us-east-2c"]

      public_subnets     = [ "10.100.128.0/24", "10.100.129.0/24", "10.100.130.0/24" ] # layer 0
      private_subnets    = [ "10.100.136.0/21", "10.100.144.0/21", "10.100.152.0/21" ] # layer 1
      database_subnets   = [ "10.100.160.0/24", "10.100.161.0/24", "10.100.162.0/24" ] # layer 2
      tgw_attach_subnets = [ "10.100.163.0/28", "10.100.163.16/28", "10.100.163.32/28" ] # layer 3



### 2. Using five layers

Now consider another VPC with a sequence of 5 layers: Public, Private, Infra, DB, TGW attach (24,21,23,24,28)

    ## Example 2
    $ cat data/example-2.json
    {
      "cidr": "10.100.128.0/18" ,
      "region": "us-west-1",
      "subnets": [
        { "layer": "0", "name": "public_subnets",     "netmask": "24", "azs": "3" },
        { "layer": "1", "name": "private_subnets",    "netmask": "21", "azs": "3" },
        { "layer": "2", "name": "intra_subnets",      "netmask": "23", "azs": "3" },
        { "layer": "3", "name": "database_subnets",   "netmask": "24", "azs": "3" },
        { "layer": "4", "name": "tgw_attach_subnets", "netmask": "28", "azs": "3" }
      ]
    }

    $ bin/subnetcalc data/example-2.json -o json -w 120  # json output width
    {'cidr': '10.100.128.0/18',
     'region': 'us-west-1',
     'azs': ['us-west-1a', 'us-west-1b', 'us-west-1c'],
     'subnets': [{'layer': '0',
                  'name': 'public_subnets',
                  'subnets': ['10.100.128.0/24', '10.100.129.0/24', '10.100.130.0/24']},
                 {'layer': '1',
                  'name': 'private_subnets',
                  'subnets': ['10.100.136.0/21', '10.100.144.0/21', '10.100.152.0/21']},
                 {'layer': '2',
                  'name': 'intra_subnets',
                  'subnets': ['10.100.160.0/23', '10.100.162.0/23', '10.100.164.0/23']},
                 {'layer': '3',
                  'name': 'database_subnets',
                  'subnets': ['10.100.166.0/24', '10.100.167.0/24', '10.100.168.0/24']},
                 {'layer': '4',
                  'name': 'tgw_attach_subnets',
                  'subnets': ['10.100.169.0/28', '10.100.169.16/28', '10.100.169.32/28']}]}


    $ bin/subnetcalc data/example-2.json -o tf > my-terraform.tfvars  # save tf script
    $ cat my-terraform.tfvars

      ## Terraform output

      cidr = "10.100.128.0/18"
      azs  = ["us-west-1a", "us-west-1b", "us-west-1c"]

      public_subnets     = [ "10.100.128.0/24", "10.100.129.0/24", "10.100.130.0/24" ] # layer 0
      private_subnets    = [ "10.100.136.0/21", "10.100.144.0/21", "10.100.152.0/21" ] # layer 1
      intra_subnets      = [ "10.100.160.0/23", "10.100.162.0/23", "10.100.164.0/23" ] # layer 2
      database_subnets   = [ "10.100.166.0/24", "10.100.167.0/24", "10.100.168.0/24" ] # layer 3
      tgw_attach_subnets = [ "10.100.169.0/28", "10.100.169.16/28", "10.100.169.32/28" ] # layer 4


## How is this calculated?

By using Python `ipaddress` standard library is possible to allocate successive `prefixes` by different sizes.

As an example, this is a list containing `all_prefixes` for a specific `netmask/prefix`:

    $ python3
    >>> import ipaddress
    >>> all_prefixes = list( ipaddress.ip_network( '10.100.128.0/18' ).subnets( new_prefix = 21 ) )
    >>> from pprint import pp
    >>> pp(all_prefixes)
    [IPv4Network('10.100.128.0/21'),
     IPv4Network('10.100.136.0/21'),
     IPv4Network('10.100.144.0/21'),
     IPv4Network('10.100.152.0/21'),
     IPv4Network('10.100.160.0/21'),
     IPv4Network('10.100.168.0/21'),
     IPv4Network('10.100.176.0/21'),
     IPv4Network('10.100.184.0/21')]

For more details see [this document](docs/subnetcalc.md).


Refereces for `ipaddress`:
- https://docs.python.org/3/howto/ipaddress.html
- https://docs.python.org/3/library/ipaddress.html


## Troubleshooting

For more details see [this document](docs/subnetcalc.md).


## Development: how can I try this?

To run locally and get into the details:

    # Git stuff
    $ git clone ...
    $ git checkout release          # what is 'new' before next release

    # Python stuff
    $ make                          # make default: show help for make
    $ make venv
    $ source .venv/bin/activate
    $ make req req-dev
    $ make test                     # if you are curious

    # Use it
    $ ls -l /data/                  # sample JSON files
    $ bin/subnet -h                 # just in case...
    $ bin/subnet data/default.json  # Fun!


### Develpment: did you test this stuff?

Yes, sir...!


![make tests: simple](imgs/subnetcalc.make.tests.1.png)

[![Codefresh build status]( https://g.codefresh.io/api/badges/pipeline/pismo/Click-n-Create%2Fsubnetcalc?type=cf-1&key=eyJhbGciOiJIUzI1NiJ9.NjAxOTk1NjM1YzUyOWRiZDQzOTNlY2U5.ABCaPDSIUgw4UDE_tYjyLnqsuj85ISwyr1Pjd4jrWEo)]( https://g.codefresh.io/pipelines/edit/new/builds?id=64d66e187626b352b74e7179&pipeline=subnetcalc&projects=Click-n-Create&projectId=64d643f77626b3668d4e70ec)