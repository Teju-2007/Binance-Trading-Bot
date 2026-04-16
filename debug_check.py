import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_binance_client():
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_SECRET_KEY')
    
    if not api_key or not api_secret:
        return None, "Error: Missing API_KEY or SECRET_KEY in .env file."

    try:
        # 1. Initialize with testnet=True
        client = Client(api_key, api_secret, testnet=True)
        
        # 2. MANDATORY: Force the URLs to the Demo/Mock server
        # This prevents the bot from accidentally calling the real Binance.com
        client.API_URL = 'https://testnet.binancefuture.com/fapi'
        client.BASE_URL = 'https://testnet.binancefuture.com'
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        
        # 3. Test the connection specifically for Futures
        # If this line passes, the client is valid for trading
        client.futures_account_balance()
        
        return client, None
    except Exception as e:
        return None, f"Connection Failed: {str(e)}"

def get_binance_client_safe():
    return get_binance_client()