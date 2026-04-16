from binance.enums import *

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity,
        }

        # Add price if it's a LIMIT order
        if order_type.upper() == 'LIMIT':
            if not price:
                return False, "Price is required for LIMIT orders."
            params['price'] = price
            params['timeInForce'] = 'GTC'

        # Execute the trade
        order = client.futures_create_order(**params)
        return True, order
    except Exception as e:
        return False, str(e)