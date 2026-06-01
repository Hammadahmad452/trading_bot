import time
import hmac
import hashlib
import requests
import logging

class BinanceFuturesTestnetClient:
    def __init__(self, api_key, api_secret):
        self.base_url = "https://testnet.binancefuture.com"
        self.api_key = api_key
        self.api_secret = api_secret

    def _generate_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"
        url = self.base_url + endpoint
        
        timestamp = int(time.time() * 1000)
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": timestamp
        }
        
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = self._generate_signature(query_string)
        query_string += f"&signature={signature}"

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        logging.info(f"Sending Order Request to Binance Testnet: {url}")
        
        try:
            response = requests.post(url, data=query_string, headers=headers, timeout=10)
            response_json = response.json()
            
            if response.status_code == 200:
                logging.info(f"Order Placed Successfully. Response: {response_json}")
                return True, response_json
            else:
                logging.error(f"Binance API Error (Status {response.status_code}): {response_json}")
                return False, response_json
                
        except requests.exceptions.RequestException as e:
            logging.error(f"Network Connection Error: {str(e)}")
            return False, {"error": "Network Connection Failed", "details": str(e)}