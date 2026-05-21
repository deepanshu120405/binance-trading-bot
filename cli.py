import argparse

from colorama import Fore, init

from bot.client import get_client
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)
from bot.logging_config import setup_logger

init(autoreset=True)

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

try:

    symbol = args.symbol.upper()

    side = validate_side(args.side)

    order_type = validate_order_type(args.type)

    quantity = validate_quantity(args.quantity)

    price = args.price

    if order_type == "LIMIT" and not price:
        raise ValueError(
            "LIMIT order requires price"
        )

    print(Fore.CYAN + "\n===== ORDER REQUEST =====")

    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {quantity}")

    if price:
        print(f"Price: {price}")

    client = get_client()

    order = place_order(
        client,
        symbol,
        side,
        order_type,
        quantity,
        price
    )

    if order:

        print(Fore.GREEN + "\n===== ORDER RESPONSE =====")

        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Qty: {order['executedQty']}")
        print(f"Average Price: {order['avgPrice']}")

        print(
            Fore.GREEN +
            "\nOrder placed successfully!"
        )

    else:

        print(Fore.RED + "\nOrder Failed")

except Exception as e:

    print(Fore.RED + f"\nError: {str(e)}")