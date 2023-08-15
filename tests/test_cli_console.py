
import pytest
import re

#
# pytest/fixture/script_runner:
#   https://pypi.org/project/pytest-console-scripts/
#

## GIVEN 'bin/subnetcalc' accepts input using '-f'
## WHERE '-f' is 'filename'
## THEN  cli output should be correctly produced

_params_out = [
  pytest.param( ['bin/subnetcalc'                                , r'usage: subnetcalc \[-h\]'                            ], id='noargs'),

  pytest.param( ['bin/subnetcalc -f data/default.json -o tf'     , r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='filename_tf'  ),
  pytest.param( ['bin/subnetcalc -f data/default.json -o text'   , r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='filename_text'),
  pytest.param( ['bin/subnetcalc -f data/default.json -o json'   , r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"], id='filename_json'),

  pytest.param( ['cat data/default.json | bin/subnetcalc -o tf'  , r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='stdin_tf'  ),
  pytest.param( ['cat data/default.json | bin/subnetcalc -o text', r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='stdin_text'),
  pytest.param( ['cat data/default.json | bin/subnetcalc -o json', r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"], id='stdin_json'),
]


## GIVEN 'bin/subnetcalc' accepts input from STDIN
## WHERE STDIN is given via a '|' pipe
## AND   '-f' is also given as an option
## THEN  cli output should be produced from '-f' option

_params_err = [
  pytest.param( ['bin/subnetcalc -f data/default.json -o tf -l'                           , r'logging.log_init'       ], id='filename_logging'  ),
  pytest.param( ['cat data/default.json | bin/subnetcalc -f data/example-2.json -w 120 -l', r'Using STDIN and option' ], id='stdin_logging'),
]


@pytest.mark.parametrize('args', _params_out)
@pytest.mark.script_launch_mode('subprocess')
def test_console_out(script_runner, args):
  """call 'bin/subnetcalc' with 'args'"""

  pattern = args[1] # r'': use 'raw' to scape '[' and avoid regex errors

  cmd = args[0]
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)


@pytest.mark.parametrize('args', _params_err)
@pytest.mark.script_launch_mode('subprocess')
def test_console_err(script_runner, args):
  """pipe to 'bin/subnetcalc' with '-f' """

  # AZs from 'example-2.json'
  pattern = args[1]

  cmd = args[0]
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stderr, re.M)
