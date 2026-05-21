import logging

def place_order(
    client,
    symbol,
    side,
    order_type,
    quantity,
    price=None
):

    try:

        logging.info(
            f"Creating order: {symbol} {side} {order_type}"
        )

        order = client.create_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        logging.info(f"Order Success: {order}")

        return order

    except Exception as e:

        logging.error(f"Order Failed: {str(e)}")

        return None