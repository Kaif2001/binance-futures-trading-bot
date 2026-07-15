# Binance Futures Trading Bot

## Overview

This project is a Python-based command-line trading bot developed as part of a Python Developer internship assignment.

The application provides a clean and modular structure for placing MARKET and LIMIT orders on Binance Futures. When API credentials are not configured, the application automatically runs in Simulation Mode, allowing the project to be tested without connecting to Binance.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command-line interface using argparse
- Input validation
- Logging of requests and responses
- Error handling
- Environment variable support using .env
- Simulation mode when API credentials are unavailable

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── trading.log
```

---

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Example Commands

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
```

---

## Simulation Mode

If API credentials are not configured in the `.env` file, the application automatically runs in Simulation Mode.

This allows users to:

- Test the application
- Validate inputs
- Generate logs
- Verify CLI functionality

without placing real orders.

---

## Logging

Application logs are stored in:

```
trading.log
```

Each execution records:

- Request details
- Response details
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
