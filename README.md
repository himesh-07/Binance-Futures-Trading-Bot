# 🤖  Binance Futures Testnet Trading Bot

A Python CLI application that places Market and Limit orders on Binance Futures Testnet (USDT-M).

## Key Features

* Place MARKET and LIMIT orders
* BUY and SELL support
* Input validation
* Logging to file
* Exception handling
* Environment variable support
* Modular project structure

##  Folder Structure
 
```
TRADING BOT/
│
├── bot/
│   ├── __init__.py       # Re-exports Client, OrderService, OrderValidator
│   ├── client.py         # Binance API client (python-binance, testnet)
│   ├── orders.py         # Order service — builds params, prints results
│   ├── validators.py     # Input validation (symbol, side, qty, price...)
│   └── logging_config.py  # Rotating log file + console logging setup
│
├── cli.py                 # CLI entry point (argparse)
├── requirements.txt       # Python dependencies
├── .env                   # Your API credentials
├── README.md              # Entire detail of project

    
```
 
## Installation

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
api_key=your_api_key
api_key=your_api_secret
```
## Get Api here:
```
https://testnet.binancefuture.com
```
## Usage

Market Order:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit Order:

```bash   
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```
 ## Examples
 
```bash

MARKET Order

REQUEST

2026-06-01 18:56:50,961 | INFO | REQUEST: {
'symbol': 'BTCUSDT',
'side': 'BUY',
'type': 'MARKET',
'quantity': 0.001
}

RESPONSE

2026-06-01 18:56:51,568 | INFO | RESPONSE: {
'orderId': 13699396930,
'symbol': 'BTCUSDT',
'status': 'NEW',
'type': 'MARKET',
'side': 'BUY',
'origQty': '0.0010',
'executedQty': '0.0000'
}
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
LIMIT Order

REQUEST

2026-06-01 19:00:29,127 | INFO | REQUEST: {
'symbol': 'BTCUSDT',
'side': 'BUY',
'type': 'LIMIT',
'quantity': 0.001,
'price': 50000.0,
'timeInForce': 'GTC'
}

RESPONSE

2026-06-01 19:00:29,796 | INFO | RESPONSE: {
'orderId': 13699652737,
'symbol': 'BTCUSDT',
'status': 'NEW',
'type': 'LIMIT',
'side': 'BUY',
'price': '50000.00',
'origQty': '0.0010',
'executedQty': '0.0000'
}
```
 
##  Sample Output >>
 
```
──────────────────────────────────────────────
 ====ORDER SUMMARY====
──────────────────────────────────────────────
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
──────────────────────────────────────────────
──────────────────────────────────────────────
====ORDER RESPONSE====
──────────────────────────────────────────────
  Order ID   : 394284726
  Status     : FILLED
  ExecutedQty: 0.001
  Avg Price  : 10,5000
SUCESS: ORDER PLACED
```
Tools & Technologies Used
*  Python 3.x – Core programming language
*  Binance Futures Testnet API – Order execution and market data
*  python-binance – Binance API integration
*  python-dotenv – Environment variable management
*  argparse – Command-line interface (CLI) handling
*  logging – Request, response, and error logging

## Logging

Logs are stored in file :  

```text
trading_bot.log
```

                                              


+--------------------------------------------------+
|   © Made by Himesh Thakur ❤️                     |
+--------------------------------------------------+
