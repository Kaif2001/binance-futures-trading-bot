# Binance Futures Trading Bot

## Overview

This project is a Python-based command-line trading bot developed as part of a Python Developer internship assignment.

The application provides a clean and modular structure for placing MARKET and LIMIT orders on Binance Futures (USDT-M).

The bot supports two modes:

- **Real Binance Futures Testnet/Demo Trading** using API credentials stored in a `.env` file.
- **Simulation Mode** when API credentials are not available.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command-line interface using argparse
- Input validation
- Logging of API requests and responses
- Error handling
- Environment variable support using `.env`
- Simulation mode for testing without API credentials

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Configure API Keys

Create a `.env` file in the project root.

Example:

```text
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

## Example Commands

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

## Logging

Logs are written to:

```
trading.log
```

Each execution records:

- Order Request
- Order Response
- Errors (if any)

---

## Technologies Used

- Python 3.10
- python-binance
- python-dotenv
- argparse
- requests

---

## Author

**Mohammed Kaif**