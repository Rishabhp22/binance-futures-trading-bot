# Validate BUY / SELL side
def validate_side(side):
    side = side.upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    return side


# Validate MARKET / LIMIT order type
def validate_order_type(order_type):
    order_type = order_type.upper()

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    return order_type


# Validate quantity
def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    return quantity


# Validate price for LIMIT orders
def validate_price(order_type, price):
    if order_type.upper() == "LIMIT":

        if price is None:
            raise ValueError("Price is required for LIMIT orders")

        if price <= 0:
            raise ValueError("Price must be greater than 0")

    return price


# Validate symbol
def validate_symbol(symbol):
    if not symbol:
        raise ValueError("Symbol cannot be empty")

    return symbol.upper()