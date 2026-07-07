import logging

logger = logging.getLogger("trading_bot")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.FileHandler("bot.log")
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
