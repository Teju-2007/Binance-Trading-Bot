import argparse
from client import get_binance_client
from orders import place_order
from logger import bot_logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument('--symbol', type=str, required=True, help="e.g. BTCUSDT")
    parser.add_argument('--side', type=str, required=True, choices=['BUY', 'SELL'])
    parser.add_argument('--type', type=str, required=True, choices=['MARKET', 'LIMIT'])
    parser.add_argument('--quantity', type=float, required=True)
    parser.add_argument('--price', type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    bot_logger.info(f"Request: {args.side} {args.quantity} {args.symbol} ({args.type})")

    client, error = get_binance_client()
    if error:
        bot_logger.error(error)
        print(f"Error: {error}")
        return

    success, result = place_order(client, args.symbol, args.side, args.type, args.quantity, args.price)

    if success:
        msg = f" Order Successful! ID: {result.get('orderId')} | Status: {result.get('status')}"
        bot_logger.info(msg)
        print(msg)
        print(result)
    else:
        bot_logger.error(f" Order Failed: {result}")
        print(f"Error: {result}")

if __name__ == "__main__":
    main()