import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_binance_client():
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_SECRET_KEY')
    
    if not api_key or not api_secret:
        return None, "Missing API_KEY or SECRET_KEY in .env"

    try:
        # Initialize for Testnet
        client = Client(api_key, api_secret, testnet=True)
        # Force URLs to the Futures Demo server
        client.API_URL = 'https://testnet.binancefuture.com/fapi'
        client.BASE_URL = 'https://testnet.binancefuture.com'
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        
        return client, None
    except Exception as e:
        return None, f"Connection Failed: {str(e)}"