from Bot.logging_config import logger


def place_order(
    client,
    symbol,
    side,
    order_type,
    quantity,
    price=None 
):
     # test a code for errors 
    try:
          
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }

        if order_type.upper() == "LIMIT":

            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"REQUEST: {params}")

        response = client.create_order(**params)

        logger.info(f"RESPONSE: {response}")

        return response

    except ValueError as e:  # when network is failure

        logger.error(f"ORDER ERROR: {str(e)}")
        raise

    except Exception as e:

        logger.error(f"API Error:{str(e)}")
        raise