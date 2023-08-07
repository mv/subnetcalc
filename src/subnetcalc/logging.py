import logging
#mport os


def log_init(log_enable=False, log_level='INFO'):

# log_level = os.environ.get('LOGLEVEL')
# log_fmt = '{asctime:23} [{module:4}].[{funcName:8}] {levelname:8}: {message}'
  log_fmt = '{asctime} [{module}.{funcName}] {levelname}: {message}'

  if log_enable:
    logging.basicConfig( level=log_level.upper(), format=log_fmt, style='{' )
    logging.info( f'LOGLEVEL={log_level}' )
  else:
    logging.disable()

  return

# end
