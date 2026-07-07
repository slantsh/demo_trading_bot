import os

from binance.client import Client
from dotenv import load_dotenv

_ = load_dotenv()

from bot.logging_config import logger

class ClientLayer:
    BASE_URL: str = "https://testnet.binancefuture.com/fapi"

    def __init__(self):
        try:
            self.key: str = os.environ["KEY"]
            self.secret: str = os.environ["SECRET"]
        except KeyError:
            logger.error("Missing environment variable (Key or Secret).")
            raise RuntimeError("Missing environment variable (Key or Secret).")

        self.base_url: str = "https://testnet.binancefuture.com/fapi"
        self.client: Client = Client(self.key, self.secret, testnet=True)
        self.client.FUTURES_URL = self.BASE_URL

    def create_order(self, **kwargs):
        logger.info(f"API Request: create_order - Args: {kwargs}")
        try:
            response = self.client.futures_create_order(**kwargs)
            logger.info(f"API Response: {response}")
            return response
        except Exception as e:
            logger.error(f"API Error: {e}")
            raise
