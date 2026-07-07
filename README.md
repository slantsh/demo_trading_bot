# Binance Futures Testnet Trading CLI

A command-line interface for placing orders on the Binance Futures Testnet, supporting validation, error logging, and custom formatting.

## Setup Steps

1. Clone or navigate to the repository directory.
2. Install Python 3.14 or later.
3. Install project dependencies using one of the following options:

Option A (with uv):
```powershell
uv sync
```

Option B (with pip):
```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the root of the project with your Binance Futures Testnet credentials:
```env
KEY = "your_binance_testnet_api_key"
SECRET = "your_binance_testnet_api_secret"
```

## How to Run Examples

Execute the order placement commands using the CLI:

### MARKET Order Example
```powershell
uv run python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order Example
```powershell
uv run python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000
```

### STOP (Stop-Limit) Order Example
```powershell
uv run python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.001 --price 64000 --stop-price 65000
```

## Assumptions

- Operating on the Binance Futures Testnet environment.
- Only USDT-M futures contracts (pairs ending in `USDT`) are validated and supported.
- Credentials must be supplied via environmental variable environment files (`.env`).
- Quantity and price values must satisfy Binance notional minimum restrictions (>50 USDT).

## Requirements

The python dependencies required by the project are:
- `python-dotenv`: Load API keys.
- `python-binance`: Binance API client library.
- `typer`: CLI framework.
- `rich`: Formatting logs/tables in console.

These are defined in both `pyproject.toml` and `requirements.txt`.

## Log Examples

Below are extracts of execution entries from the `bot.log` file:

### MARKET Order Log
```log
2026-07-07 14:53:06,198 - trading_bot - INFO - API Request: create_order - Args: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2026-07-07 14:53:06,650 - trading_bot - INFO - API Response: {'orderId': 19798541860, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'x-Cb7ytekJ7d8050d3c26746104ee3f1', 'price': '0.00', 'origQty': '0.0010', 'executedQty': '0.0000', 'cumQty': '0.0000', 'timeInForce': 'GTC', 'type': 'MARKET', 'reduceOnly': False, 'closePosition': False, 'side': 'BUY', 'positionSide': 'BOTH', 'stopPrice': '0.00', 'workingType': 'CONTRACT_PRICE', 'priceProtect': False, 'origType': 'MARKET', 'priceMatch': 'NONE', 'selfTradePreventionMode': 'EXPIRE_MAKER', 'goodTillDate': 0, 'updateTime': 1783416186911}
```

### LIMIT Order Log
```log
2026-07-07 15:00:36,365 - trading_bot - INFO - API Request: create_order - Args: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'LIMIT', 'quantity': 0.001, 'price': 60000.0, 'timeInForce': 'GTC'}
2026-07-07 15:00:36,827 - trading_bot - INFO - API Response: {'orderId': 19799942785, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'x-Cb7ytekJ3f45f3d3bfaa58b3c9461e', 'price': '60000.00', 'origQty': '0.0010', 'executedQty': '0.0000', 'cumQty': '0.0000', 'timeInForce': 'GTC', 'type': 'LIMIT', 'reduceOnly': False, 'closePosition': False, 'side': 'BUY', 'positionSide': 'BOTH', 'stopPrice': '0.00', 'workingType': 'CONTRACT_PRICE', 'priceProtect': False, 'origType': 'LIMIT', 'priceMatch': 'NONE', 'selfTradePreventionMode': 'EXPIRE_MAKER', 'goodTillDate': 0, 'updateTime': 1783416637079}
```

### STOP Order Log
```log
2026-07-07 15:11:38,318 - trading_bot - INFO - API Request: create_order - Args: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'STOP', 'quantity': 0.001, 'price': 64000.0, 'stopPrice': 65000.0}
2026-07-07 15:11:38,788 - trading_bot - INFO - API Response: {'algoId': 1000000128450881, 'clientAlgoId': 'x-Cb7ytekJe51e03fa39ad097de4e31b', 'algoType': 'CONDITIONAL', 'orderType': 'STOP', 'symbol': 'BTCUSDT', 'side': 'BUY', 'positionSide': 'BOTH', 'timeInForce': 'GTC', 'quantity': '0.0010', 'algoStatus': 'NEW', 'triggerPrice': '65000.00', 'price': '64000.00', 'icebergQuantity': None, 'selfTradePreventionMode': 'EXPIRE_MAKER', 'workingType': 'CONTRACT_PRICE', 'priceMatch': 'NONE', 'closePosition': False, 'priceProtect': False, 'reduceOnly': False, 'createTime': 1783417299019, 'updateTime': 1783417299021, 'triggerTime': 0, 'goodTillDate': 0}
```
