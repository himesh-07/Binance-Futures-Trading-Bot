import argparse
from Bot.client import BinanceClient
from Bot.orders import place_order
from Bot.validators import validate_order
from dotenv import load_dotenv
import os

load_dotenv()
print("Current Directory:", os.getcwd())


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        type=float,
        required=True
    )

    parser.add_argument(
        "--price",
        type=float
    )

    args = parser.parse_args()

    try:

        validate_order(
            args.symbol,
            args.side.upper(),
            args.type.upper(),
            args.quantity,
            args.price
        )

        #  Error Handle for invalid Api 
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise ValueError(
                "API KEY or API SECRET they are not found in .env file"
            )
        client = BinanceClient(
            api_key=api_key,
            api_secret=api_secret
        )

        response = place_order(
            client,
            args.symbol, #eg : BTCUSDT
            args.side,
            args.type,
            args.quantity,
            args.price
        )
        
        if response is None:
            raise Exception(
                "Order placement is failed"
            )
        
        print("\n===== ORDER SUMMARY =====")

        print(f"Symbol      : {args.symbol}")
        print(f"Side        : {args.side}")
        print(f"Type        : {args.type}")
        print(f"Quantity    : {args.quantity}")

        if args.price:
            print(f"Price       : {args.price}")

        print("\n===== RESPONSE =====")


        print(
            f"Order ID    : "
            f"{response.get('orderId')}"
        )

        print(
            f"Status      : "
            f"{response.get('status')}"
        )

        print(
            f"Executed Qty : "
            f"{response.get('executedQty')}"
        )

        print(
            f"Avg Price   : "
            f"{response.get('avgPrice', 'N/A')}"
        )

        print("\nSUCCESS: Order placed")

    except Exception as e:

        print(f"\nFAILED: order not placed {e}")


if __name__ == "__main__":  # main() of file 
    main()