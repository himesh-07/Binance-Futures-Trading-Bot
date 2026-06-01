# Binance Futures Testnet Trading Bot

A Python CLI application that places Market and Limit orders on Binance Futures Testnet (USDT-M).

## Features

* Place MARKET and LIMIT orders
* BUY and SELL support
* Input validation
* Logging to file
* Exception handling
* Environment variable support
* Modular project structure

## Project Structure

trading_bot/
├── Bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── cli.py
├── requirements.txt
├── .env.example
└── README.md

## Installation

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

## Usage

Market Order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit Order:


INPUT==>
```bash   
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

## Logging

Logs are stored in file :  

```text
trading_bot.log
```
