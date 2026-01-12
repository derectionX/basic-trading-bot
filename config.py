from binance.client import Client
import os


def get_client(testnet=True):
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise RuntimeError("API keys not found in environment variables")

    client = Client(api_key, api_secret)

    if testnet:
        client.FUTURES_URL = "https://testnet.binancefuture.com"

    return client
