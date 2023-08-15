
import pytest
import re

#
# pytest/fixture/script_runner:
#   https://pypi.org/project/pytest-console-scripts/
#

## GIVEN 'bin/subnetcalc' accepts input from STDIN
## WHERE STDIN is given via a '|' pipe
## THEN  cli output should be produced from piped input

@pytest.mark.script_launch_mode('subprocess')
def test_shell_stdin_tf(script_runner):
  """pipe to 'bin/subnetcalc' with '-o tf' """

  # r'': use 'raw' to scape '[' and avoid regex errors
  pattern = r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]'

  cmd = 'cat data/default.json | bin/subnetcalc -o tf'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0


@pytest.mark.script_launch_mode('subprocess')
def test_shell_stdin_text(script_runner):
  """pipe to 'bin/subnetcalc' with '-o text' """

  pattern = r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]'

  cmd = 'cat data/default.json | bin/subnetcalc -o text'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0


@pytest.mark.script_launch_mode('subprocess')
def test_shell_stdin_json(script_runner):
  """pipe to 'bin/subnetcalc' with '-o json' """

  pattern = r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"

  cmd = 'cat data/default.json | bin/subnetcalc -o json'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0



## GIVEN 'bin/subnetcalc' accepts input from STDIN
## WHERE STDIN is given via a '|' pipe
## AND   '-f' is also given as an option
## THEN  cli output should be produced from '-f' option

#pytest.mark.filterwarnings("ignore:Using STDIN and option '-f|--filename'")
@pytest.mark.script_launch_mode('subprocess')
def test_shell_stdin_and_filename(script_runner):
  """pipe to 'bin/subnetcalc' with '-f' """

  # AZs from 'example-2.json'
  pattern = r"'azs': \['us-west-1a', 'us-west-1b', 'us-west-1c'\],"

  cmd = 'cat data/default.json | bin/subnetcalc -f data/example-2.json'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0
