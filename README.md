# Binance Futures Trading Bot (USDT-M)

A Python-based CLI application designed to interact with the Binance Futures Testnet. This bot allows users to place Market and Limit orders (BUY/SELL) via the command line.

## Features
- **Market Orders**: Immediate execution for BUY and SELL sides.
- **Limit Orders**: Price-specific execution with validation.
- **Structured Logging**: All API interactions and errors are saved to `logs/trade_history.log`.
- **Environment Safety**: Uses `.env` for secure API key management.

## Setup Instructions
1. **Clone the repo**:
   ```bash
   git clone <your-github-link>
   cd "Binance Trading Bot"