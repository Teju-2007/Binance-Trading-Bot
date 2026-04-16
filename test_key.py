import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

api_key = os.getenv('BINANCE_API_KEY')
# Read the private key content
with open('private_key.pem', 'r') as f:
    private_key_content = f.read()

print(f"--- Diagnostic ---")
print(f"API Key starts with: {api_key[:5]}...")
print(f"Private Key loaded: {private_key_content[:20]}...")

try:
    # Attempt a simple account fetch
    client = Client(api_key, private_key=private_key_content, testnet=True)
    account = client.futures_account_info()
    print(" SUCCESS! Connection established.")
except Exception as e:
    print(f" FAILED: {e}")