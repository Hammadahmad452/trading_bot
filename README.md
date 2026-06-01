# Simplified Trading Bot (Binance Futures Testnet)

A lightweight, structured Python CLI application to place Market and Limit orders on the Binance Futures Testnet (USDT-M) with complete validation, structured logging, and robust error handling.

## Project Structure
```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance custom REST wrapper
│   ├── orders.py           # Order execution logic coordinator
│   ├── validators.py       # Comprehensive input validator
│   └── logging_config.py   # Configures logger handler for file and terminal
│
├── cli.py                  # Main Entry point using Click framework
├── README.md
└── requirements.txt