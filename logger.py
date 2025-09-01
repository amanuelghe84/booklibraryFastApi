import logging

"""
1. get a logger with a name


"""
#1. get a logger with a name
logger = logging.getLogger("My LOGGER")

# 2. set a level to the logger [DEBUG INFO WARNING ERROR  CRITICAL]
logger.setLevel(logging.INFO)

# 3.  set log output destination, in our case terminal is the destination
console_log_handler = logging.StreamHandler()
# [4] create and set log format
custom_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")  # log format

console_log_handler.setFormatter(custom_formatter) # set terminal output format to be custom_formatter

# 5. bind the terminal output to the logger
logger.addHandler(console_log_handler)



logger.info("App started")
logger.error("Something went wrong")
logger.warning("warning message")
