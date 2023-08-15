
import sys
import subprocess
import pytest


# sys.stdin.isatty():
#   True: using '-f'
#   False: using '|'
# Example:
#   $ python -c 'import sys; print(sys.stdin.isatty())'       # True
#   $ echo | python -c 'import sys; print sys.stdin.isatty()' # False


def test_tty_stdin():

  cmd =  'echo | python3 -c \'import sys;print(f"[isatty:{sys.stdin.isatty()}]",end="")\''

  _res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
  _out = _res.stdout
  _err = _res.stderr
  _ret = _res.returncode

  # '|': makes tty() 'False'
  expect = '[isatty:False]'
  assert _out == expect


def test_tty_cmd(pytestconfig):

  cmd =  'python3 -c \'import sys;print(f"[isatty:{sys.stdin.isatty()}]",end="")\''

  _res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
  _out = _res.stdout
  _err = _res.stderr
  _ret = _res.returncode


  if sys.stdin.isatty(): # pytest -s: makes tty() 'True'
    expect = '[isatty:True]'

    print(f'\n ## Detected: _out = {_out}')
    print(f" ## Warning: Used 'pytest -s'. Value should really be 'expect = FALSE'")
    print(f" ## Option: [--capture {pytestconfig.getoption('capture')}]")

  else:
    # pytest default: makes tty() 'False'
    expect = '[isatty:False]'

  assert _out == expect
