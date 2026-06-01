import logging

logging.basicConfig(
    filename="trading_bot.log",  # this file is store output data 
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"



)


logger = logging.getLogger(__name__)