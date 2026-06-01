from bot.validators import validate_inputs
from bot.client import BinanceFuturesTestnetClient
import logging

def execute_bot_order(api_key, api_secret, symbol, side, order_type, quantity, price):
    try:
        s, sd, t, q, p = validate_inputs(symbol, side, order_type, quantity, price)
        client = BinanceFuturesTestnetClient(api_key, api_secret)
        success, response = client.place_order(s, sd, t, q, p)
        return success, response
        
    except ValueError as val_err:
        logging.error(f"Validation Input Error: {str(val_err)}")
        return False, {"error": "Validation Error", "message": str(val_err)}
    except Exception as e:
        logging.error(f"Unexpected Error occurred: {str(e)}")
        return False, {"error": "Unexpected Error", "message": str(e)}