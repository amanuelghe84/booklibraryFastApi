import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s -  %(levelname)s - %(message)s "
)

logger = logging.getLogger("LOGGER TEST")

logger.setlevel(logging.DEBUG)

console_log_handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

logger.addHandler(console_log_handler)


logging.info("App started")
logging.error("Something went wrong")
logging.warning("warning message")
