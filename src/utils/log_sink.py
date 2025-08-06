from loguru import logger
import os

def send_log(payload):
    logger.add("logs/errors.log", rotation="1 MB")
    logger.error(payload)
