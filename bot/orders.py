from bot.client import get_client
from bot.logging_config import logger

# Get reusable Binance client
client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):

    try:
        # Log order request
        logger.info(
            f"Placing order: {symbol} | {side} | {order_type} | Qty: {quantity}"
        )

        # Base parameters
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        # Add price only for LIMIT orders
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        # Place Futures order
        response = client.futures_create_order(**params)

        # Log successful response
        logger.info(f"Order response: {response}")

        return response

    except Exception as e:

        # Log error
        logger.error(f"Order failed: {str(e)}")

        # Raise exception again
        raise