# Binance Futures Testnet Trading Bot

A professional command-line based trading bot built using Python and Binance Futures Testnet API.
This application allows users to place MARKET and LIMIT orders directly from the terminal with proper validation, logging, and clean CLI output.

The project follows a modular backend architecture with reusable components for API handling, validation, logging, and order execution.

---

# Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL operations
* Binance Futures Testnet integration
* Input validation system
* Exception and error handling
* Structured logging
* Professional CLI interface using Rich
* Modular and maintainable project structure

---

# Tech Stack

* Python 3
* python-binance
* python-dotenv
* rich

---

# Project Structure

```bash
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── screenshots/
│   ├── market-order.png
│   ├── limit-order.png
│   └── logs.png
│
├── .env
├── cli.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation & Setup

## 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

---

## 2. Move into the Project Directory

```bash
cd trading_bot
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 5. Install Required Packages

```bash
pip install -r requirements.txt
```

---

# Binance Futures Testnet Setup

1. Open Binance Futures Testnet
2. Create API Key and Secret
3. Add credentials inside the `.env` file

---

# Environment Variables

Create a `.env` file in the root directory and add:

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

---

# Running the Application

## MARKET Order Example

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## LIMIT Order Example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

---

# Screenshots

## MARKET Order Output

![Market Order Output](screenshots/market-order.png)

---

## LIMIT Order Output

![Limit Order Output](screenshots/limit-order.png)

---

## Logging Output

![Logs Output](screenshots/logs.png)

---

# Input Validation

The application validates:

* Trading symbol
* BUY / SELL side
* MARKET / LIMIT order type
* Quantity greater than 0
* Price for LIMIT orders

---

# Logging System

All order requests, responses, and errors are stored in:

```bash
logs/trading.log
```

---

# Error Handling

The application handles:

* Invalid CLI arguments
* Invalid order configurations
* Binance API errors
* Network-related failures

---

# Example Successful Response

```bash
ORDER SUCCESS

Order ID       : 13123907883
Status         : NEW
Executed Qty   : 0.0000
Average Price  : 0.00
```

---

# Example Failed Response

```bash
ORDER FAILED

Error: Side must be BUY or SELL
```

---

# Architecture Overview

The application follows a modular structure:

```text
CLI → Validators → Orders → Binance Client → Binance Futures API
```

This separation improves:

* readability
* maintainability
* debugging
* scalability

---

# Future Improvements

* Stop-Limit orders
* Interactive menu system
* Real-time price tracking
* Position management
* Portfolio tracking
* Trade history export

---

# Author

Rishabh Poddar
