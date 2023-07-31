
import pytest
import argparse
import re

import subnetcalc


#
# pytest/capsys:
#   capture sys.stdout/stderr
#   https://docs.pytest.org/en/7.1.x/how-to/capture-stdout-stderr.html
#   https://jugmac00.github.io/blog/testing-argparse-applications-the-better-way/
#   https://docs.python.org/3/library/argparse.html#beyond-sys-argv
#

def test_run_no_args(capsys):
  try:
    subnetcalc.cli.run([])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = 'subnetcalc: error: the following arguments are required: filename'
  assert re.search(pattern, result.err, re.M)


def test_run_help(capsys):
  try:
    subnetcalc.cli.run(['-h'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '^options:\n  -h, --help'
  assert re.search(pattern, result.out, re.M)


def test_run_version(capsys):
  try:
    subnetcalc.cli.run(['-V'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = subnetcalc.__version__
  assert re.search(pattern, result.out)


def test_run_logging(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-o','text','-l','-v'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = "## Logging:  True"
  assert re.search(pattern, result.out, re.M)


def test_run_filename(capsys):
  try:
    subnetcalc.cli.run(['data/default.json'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = "'10.100.8.0/24'"
  assert re.search(pattern, result.out, re.M)


def test_run_filename_cidr(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-c','10.200.128.0/18'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = "'10.200.129.0/24'"
  assert re.search(pattern, result.out, re.M)


def test_run_filename_region(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-o','text','-r','ap-north-1'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # at least one expected az
  pattern = '"ap-north-1a"'
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_text(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-o','text'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '## Text output'
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_tf(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-o','tf'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '## Terraform output'
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_json(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-o','json'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '-' * 80
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_json_40(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-o','json', '-w','10'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '-' * 40
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_json_180(capsys):
  try:
    subnetcalc.cli.run(['data/default.json','-v','-o','json', '-w','200'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '-' * 180
  assert re.search(pattern, result.out, re.M)
