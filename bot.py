import sys
from binance.enums import ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT, TIME_IN_FORCE_GTC

from config import get_client
from logger import logger


class BasicBot:
    def __init__(self, testnet=True):
        self.client = get_client(testnet=testnet)

    def _validate(self, symbol, side, quantity):
        if not symbol.endswith("USDT"):
            raise ValueError("Only USDT-M Futures symbols are allowed")

        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")

        if float(quantity) <= 0:
            raise ValueError("Quantity must be greater than zero")

    def place_market_order(self, symbol, side, quantity):
        try:
            self._validate(symbol, side, quantity)

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )

            logger.info(f"Market order placed: {order}")
            print("✅ Market order executed successfully")
            print(order)

        except Exception as e:
            logger.error(f"Market order error: {e}")
            print("❌ Error placing market order:", e)

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            self._validate(symbol, side, quantity)

            if float(price) <= 0:
                raise ValueError("Price must be greater than zero")

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )

            logger.info(f"Limit order placed: {order}")
            print("✅ Limit order placed successfully")
            print(order)

        except Exception as e:
            logger.error(f"Limit order error: {e}")
            print("❌ Error placing limit order:", e)


# ---------------- CLI ENTRY POINT ----------------

def print_usage():
    print("""
Usage:
  Market Order:
    python bot.py MARKET BTCUSDT BUY 0.01

  Limit Order:
    python bot.py LIMIT BTCUSDT SELL 0.01 45000
""")


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print_usage()
        sys.exit(1)

    order_type = sys.argv[1].upper()
    bot = BasicBot(testnet=True)

    if order_type == "MARKET":
        _, _, symbol, side, quantity = sys.argv
        bot.place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        if len(sys.argv) != 6:
            print_usage()
            sys.exit(1)

        _, _, symbol, side, quantity, price = sys.argv
        bot.place_limit_order(symbol, side, quantity, price)

    else:
        print("❌ Invalid order type")
        print_usage()
