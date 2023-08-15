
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
## WHERE parameters is a list '[]'
## THEN  cli output should be correctly produced

def test_run_no_args(capsys):
  """call cli.run() with no args """
  try:
    subnetcalc.cli.run([''])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = r'usage: subnetcalc \[-h\]'
  assert re.search(pattern, result.err, re.M)


def test_run_help(capsys):
  """call cli.run() with '-h' """
  try:
    subnetcalc.cli.run(['-h'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  pattern = '^options:\n  -h, --help'
  assert re.search(pattern, result.out, re.M)


def test_run_version(capsys):
  """call cli.run() with '-V' """
  try:
    subnetcalc.cli.run(['-V'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -V will produce the following
  pattern = subnetcalc.__version__
  assert re.search(pattern, result.out)


def test_run_logging(capsys):
  """call cli.run() with '-l' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-o','text','-l','-v'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -l will produce the following
  pattern = "## Logging:  True"
  assert re.search(pattern, result.out, re.M)


def test_run_filename(capsys):
  """call cli.run() with '-f' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # at least one expected calculated subnet from 'default.json'
  pattern = "'10.100.8.0/24'"
  assert re.search(pattern, result.out, re.M)


def test_run_filename_cidr(capsys):
  """call cli.run() with '-c' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-c','10.200.128.0/18'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # at least one expected calculated subnet after '128'
  pattern = "'10.200.129.0/24'"
  assert re.search(pattern, result.out, re.M)


def test_run_filename_region(capsys):
  """call cli.run() with '-r' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-o','text','-r','ap-north-1'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # at least one expected az
  pattern = '"ap-north-1a"'
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_tf(capsys):
  """call cli.run() with '-v -o tf' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-o','tf'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -v will produce the following
  pattern = '## Terraform output'
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_text(capsys):
  """call cli.run() with '-v -o text' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-o','text'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -v will produce the following
  pattern = '## Text output'
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_json(capsys):
  """call cli.run() with '-v -o json' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-o','json'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -v will produce the following repetion of '-'
  pattern = '-' * 80
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_json_40(capsys):
  """call cli.run() with '-v -o json -w 40' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-o','json', '-w','10'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -v will produce the following repetion of '-'
  pattern = '-' * 40
  assert re.search(pattern, result.out, re.M)


def test_run_filename_verbose_json_180(capsys):
  """call cli.run() with '-v -o json -w 180' """
  try:
    subnetcalc.cli.run(['-f', 'data/default.json','-v','-o','json', '-w','200'])
  except:
    result = capsys.readouterr()
  else:
    result = capsys.readouterr()

  # -v will produce the following repetion of '-'
  pattern = '-' * 180
  assert re.search(pattern, result.out, re.M)
