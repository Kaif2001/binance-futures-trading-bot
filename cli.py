import argparse
import logging

from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logger


def main():
    setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading Symbol")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order Quantity")
    parser.add_argument("--price", required=False, help="Price (Required for LIMIT)")

    args = parser.parse_args()

    try:

        validate_input(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n" + "=" * 50)
        print("ORDER REQUEST")
        print("=" * 50)

        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.price:
            print(f"Price    : {args.price}")

        response = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        logging.info(f"Request : {vars(args)}")
        logging.info(f"Response: {response}")

        print("\n" + "=" * 50)
        print("ORDER RESPONSE")
        print("=" * 50)

        if "error" in response:

            print("Status : FAILED")
            print("Reason :", response["error"])

        else:

            print("Status       :", response.get("status"))
            print("Order ID     :", response.get("orderId"))
            print("Executed Qty :", response.get("executedQty"))
            print("Average Price:", response.get("avgPrice"))

            if response.get("message"):
                print("Message      :", response.get("message"))

    except Exception as error:

        logging.error(str(error))
        print("\nERROR:", error)


if __name__ == "__main__":
    main()