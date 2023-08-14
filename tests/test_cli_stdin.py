
import pytest
import re

#
# pytest/script_runner:
#   https://pypi.org/project/pytest-console-scripts/
#

@pytest.mark.script_launch_mode('subprocess')
def test_stdin_tf(script_runner):

  pattern = r'azs  = \["us-east-1a", "us-east-1b", "us-east-1c"\]'

  cmd = 'cat data/default.json | bin/subnetcalc -o tf'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)


@pytest.mark.script_launch_mode('subprocess')
def test_stdin_json(script_runner):

  pattern = r'azs  : \["us-east-1a", "us-east-1b", "us-east-1c"\]'

  cmd = 'cat data/default.json | bin/subnetcalc -o text'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)


@pytest.mark.script_launch_mode('subprocess')
def test_stdin_text(script_runner):

  pattern = r"'azs': \['us-east-1a', 'us-east-1b', 'us-east-1c'\],"

  cmd = 'cat data/default.json | bin/subnetcalc -o json'
  res = script_runner.run( cmd, shell=True, check=True)

  assert re.search(pattern, res.stdout, re.M)


@pytest.mark.script_launch_mode('subprocess')
def test_stdin_no_args(script_runner):

  pattern = r'usage: subnetcalc \[-h\]'

  cmd = 'bin/subnetcalc'
  res = script_runner.run( cmd, shell=True, check=True )

  assert re.search(pattern, res.stdout, re.M)
