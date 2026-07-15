import os

from dotenv import load_dotenv

try:
    from binance.client import Client
except ImportError:
    Client = None


load_dotenv()


def get_client():
    """
    Create and return a Binance client.
    Returns None if API keys are not configured.
    """

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")


    if not api_key or not api_secret:
        print("API keys not found in .env file.")
        return None

    if Client is None:
        print("python-binance library is not installed.")
        return None

    client = Client(
        api_key,
        api_secret,
        testnet=True
    )

    return client