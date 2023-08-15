
import pytest
import re

#
# pytest/fixture/script_runner:
#   https://pypi.org/project/pytest-console-scripts/
#

## GIVEN 'bin/subnetcalc' accepts input using '-f'
## WHERE '-f' is 'filename'
## THEN  cli output should be correctly produced

@pytest.mark.script_launch_mode('subprocess')
def test_shell_filename_tf(script_runner):
  """call 'bin/subnetcalc' with '-o tf' """

  # r'': use 'raw' to scape '[' and avoid regex errors
  pattern = r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]'

  cmd = 'bin/subnetcalc -f data/default.json -o tf'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
# assert res.returncode == 0


@pytest.mark.script_launch_mode('subprocess')
def test_shell_filename_text(script_runner):
  """call 'bin/subnetcalc' with '-o text' """

  pattern = r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"

  cmd = 'bin/subnetcalc -f data/default.json -o json'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0


@pytest.mark.script_launch_mode('subprocess')
def test_shell_filename_json(script_runner):
  """call 'bin/subnetcalc' with '-o json' """

  pattern = r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]'

  cmd = 'bin/subnetcalc -f data/default.json -o text'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0


@pytest.mark.script_launch_mode('subprocess')
def test_shell_filename_no_args(script_runner):
  """call 'bin/subnetcalc' with no args """

  pattern = r'usage: subnetcalc \[-h\]'

  cmd = 'bin/subnetcalc'
  res = script_runner.run( cmd, shell=True, check=True )

  assert re.search(pattern, res.stdout, re.M)
  assert res.returncode == 0
