
import pytest
import argparse
import re

import subnetcalc


#
# pytest/fixture/capsys:
#   capture sys.stdout/stderr
#   https://docs.pytest.org/en/7.1.x/how-to/capture-stdout-stderr.html
#   https://jugmac00.github.io/blog/testing-argparse-applications-the-better-way/
#   https://docs.python.org/3/library/argparse.html#beyond-sys-argv
#

## GIVEN 'subnetcalc.cli.run' receives 'sys.argv'
## WHERE 'sys.argv' is a list '[]'
## THEN  cli output should be correctly produced

_params_out = [
  pytest.param( [ ['-h']                                                            , '^options:\n  -h, --help' ], id='help'),
  pytest.param( [ ['-V']                                                            , subnetcalc.__version__    ], id='version'),
  pytest.param( [ ['-f', 'data/default.json'                                       ], '10.100.8.0/24'           ], id='filename' ),
  pytest.param( [ ['-f', 'data/default.json','-v','-l'                             ], '## Logging:  True'       ], id='logging' ),
  pytest.param( [ ['-f', 'data/default.json','-v','-c','10.200.128.0/18'           ], '10.200.129.0/24'         ], id='cidr'),
  pytest.param( [ ['-f', 'data/default.json','-v','-r','ap-north-1'                ], 'ap-north-1a'             ], id='region'),
  pytest.param( [ ['-f', 'data/default.json','-v','-o','tf'                        ], '## Terraform output'     ], id='tf'),
  pytest.param( [ ['-f', 'data/default.json','-v','-o','text'                      ], '## Text output'          ], id='text'),
  pytest.param( [ ['-f', 'data/default.json','-v','-o','json'                      ], '-' * 80                  ], id='json'),
  pytest.param( [ ['-f', 'data/default.json','-v','-o','json', '-w','10'           ], '-' * 40                  ], id='json_80'),
  pytest.param( [ ['-f', 'data/default.json','-v','-o','json', '-w','200'          ], '-' * 180                 ], id='json_120'),
  pytest.param( [ ['-f', 'data/default.no-cidr.json','-c', '10.0.0.0/16','-o','tf' ], 'cidr = "10.0.0.0/16"'    ], id='no_cidr_cli_ok'),
  pytest.param( [ ['-f', 'data/default.no-cidr.json','-o','tf'                     ], 'no value given in CLI or in JSON file.'], id='no_cidr_cli_error'),
]

_params_err = [
  pytest.param( [ [], '', ], id='noargs' )
]


##
## capsys/stdout
##
@pytest.mark.parametrize('args', _params_out)
def test_cli_run_out(capsys, args):
  """call cli.run() with args """
  try:
    subnetcalc.cli.run(args[0])
  except:
    result = capsys.readouterr() # captures stdin/stdout/stderr
  else:
    result = capsys.readouterr()

  pattern = args[1]
  assert re.search(pattern, result.out, re.M)


##
## capsys/stderr
##
@pytest.mark.parametrize('args', _params_err)
def test_cli_run_err(capsys, args):
  """call cli.run() with args """
  try:
    subnetcalc.cli.run(args[0])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = args[1]
  assert re.search(pattern, result.err, re.M)
