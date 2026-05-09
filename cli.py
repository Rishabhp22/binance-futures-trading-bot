import argparse

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

from bot.orders import place_order


# Rich console
console = Console()


# Create argument parser
parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

# CLI arguments
parser.add_argument(
    "--symbol",
    required=True,
    help="Trading symbol"
)

parser.add_argument(
    "--side",
    required=True,
    help="BUY or SELL"
)

parser.add_argument(
    "--type",
    required=True,
    help="MARKET or LIMIT"
)

parser.add_argument(
    "--quantity",
    required=True,
    type=float,
    help="Order quantity"
)

parser.add_argument(
    "--price",
    type=float,
    help="Price for LIMIT orders"
)

# Parse arguments
args = parser.parse_args()


try:

    # Validate inputs
    symbol = validate_symbol(args.symbol)

    side = validate_side(args.side)

    order_type = validate_order_type(args.type)

    quantity = validate_quantity(args.quantity)

    price = validate_price(order_type, args.price)

    # Order request table
    request_table = Table(
        title="Order Request",
        show_header=True,
        header_style="bold cyan"
    )

    request_table.add_column("Field", style="bold white")
    request_table.add_column("Value", style="green")

    request_table.add_row("Symbol", symbol)
    request_table.add_row("Side", side)
    request_table.add_row("Order Type", order_type)
    request_table.add_row("Quantity", str(quantity))

    if price:
        request_table.add_row("Price", str(price))

    console.print(request_table)

    # Place order
    response = place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    # Success panel
    console.print(
        Panel.fit(
            "[bold green]ORDER SUCCESS[/bold green]",
            border_style="green"
        )
    )

    # Response table
    response_table = Table(
        title="Order Response",
        show_header=True,
        header_style="bold magenta"
    )

    response_table.add_column("Field", style="bold white")
    response_table.add_column("Value", style="yellow")

    response_table.add_row(
        "Order ID",
        str(response.get("orderId"))
    )

    response_table.add_row(
        "Status",
        str(response.get("status"))
    )

    response_table.add_row(
        "Executed Qty",
        str(response.get("executedQty"))
    )

    response_table.add_row(
        "Average Price",
        str(response.get("avgPrice"))
    )

    console.print(response_table)

except Exception as e:

    console.print(
        Panel.fit(
            f"[bold red]ORDER FAILED[/bold red]\n\n{str(e)}",
            border_style="red"
        )
    )