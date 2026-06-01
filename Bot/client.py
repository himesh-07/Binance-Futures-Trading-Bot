from binance.client import Client  

TESTNET_URL = "https://testnet.binancefuture.com/fapi"  # Demo  Binance Futures Testnet api 

class BinanceClient:

    def __init__(self, api_key, api_secret):

        print("KEY:", bool(api_key))
        print("SECRET:", bool(api_secret))
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = TESTNET_URL

    def create_order(self, **kwargs):
       
        response = self.client.futures_create_order(**kwargs)
       
        return response