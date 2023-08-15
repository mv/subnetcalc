
import sys
import pytest
import re

#
# pytest/fixture/script_runner:
#   https://pypi.org/project/pytest-console-scripts/
#

_params_out = [

  ## GIVEN 'bin/subnetcalc' accepts input using '-f'
  ## WHERE '-f' is 'filename'
  ## THEN  cli output should be correctly produced

  pytest.param( ['bin/subnetcalc -f data/default.json -v -o tf'     , r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='filename_tf'  ),
  pytest.param( ['bin/subnetcalc -f data/default.json -v -o text'   , r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='filename_text'),
  pytest.param( ['bin/subnetcalc -f data/default.json -v -o json'   , r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"], id='filename_json'),

  ## GIVEN 'bin/subnetcalc' accepts input using '|' as input
  ## WHERE '|' is a pipe
  ## THEN  cli output should be correctly produced

  pytest.param( ['cat data/default.json | bin/subnetcalc -v -o tf'  , r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='stdin_tf'  ),
  pytest.param( ['cat data/default.json | bin/subnetcalc -v -o text', r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]' ], id='stdin_text'),
  pytest.param( ['cat data/default.json | bin/subnetcalc -v -o json', r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"], id='stdin_json'),

  ## GIVEN 'bin/subnetcalc' accepts input from STDIN
  ## WHERE STDIN is given via a '|' pipe
  ## AND   '-f' is also given as an option
  ## THEN  cli output should be produced from '-f' option
  ## AND   use AZs from 'example-2.json'

  pytest.param( ['cat data/default.json | bin/subnetcalc -f data/example-2.json -o tf', r'azs  = \["us-west-1a", "us-west-1b", "us-west-1c"\]' ], id='stdin_filename'),
]


_params_err = [
  pytest.param( ['bin/subnetcalc -f data/default.json -o tf -l'                    , r'logging.log_init'       ], id='filename_logging'  ),
  pytest.param( ['cat data/default.json | bin/subnetcalc -f data/example-2.json -l', r'Using STDIN and option' ], id='stdin_logging'),
]


@pytest.mark.parametrize('args', _params_out)
@pytest.mark.script_launch_mode('subprocess')
def test_console_out(script_runner, args):
  """call 'bin/subnetcalc' with 'args'"""

  cmd     = args[0]
  pattern = args[1] # r'': use 'raw' to scape '[' and avoid regex errors

  _res = script_runner.run( cmd, shell=True, check=True)
  _out = _res.stdout
  _err = _res.stderr
  _ret = _res.returncode

  assert re.search(pattern, _out, re.M)



@pytest.mark.parametrize('args', _params_err)
@pytest.mark.script_launch_mode('subprocess')
def test_console_err(script_runner, args):
  """pipe to 'bin/subnetcalc' with '-f' """

  cmd     = args[0]
  pattern = args[1]

  _res = script_runner.run( cmd, shell=True, check=True)
  _out = _res.stdout
  _err = _res.stderr
  _ret = _res.returncode

  assert re.search(pattern, _err, re.M)


@pytest.mark.script_launch_mode('subprocess')
def test_console_noargs(script_runner):
  """'bin/subnetcalc' with no args """

  cmd     = 'bin/subnetcalc'
  pattern = r'error: No input given.'

  _res = script_runner.run( cmd, shell=True, check=False)
  _out = _res.stdout
  _err = _res.stderr
  _ret = _res.returncode

  assert re.search(pattern, _out, re.M)

  # 'subprocess' mode
  if sys.stdin.isatty():    # pytest -s: makes tty 'True'
    # tty true: show error earlier at 'args' validation
    assert _ret == 1
  else:
    # tty false: uses empty '|': fails later at 'json.loads'
    assert _ret == 2
