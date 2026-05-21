class FakeBinanceClient:
    
    def create_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None
    ):

        fake_response = {

            "orderId": 123456,

            "symbol": symbol,

            "side": side,

            "type": order_type,

            "quantity": quantity,

            "price": price,

            "status": "FILLED",

            "executedQty": quantity,

            "avgPrice": price if price else "Market Price"
        }

        return fake_response


def get_client():

    return FakeBinanceClient()