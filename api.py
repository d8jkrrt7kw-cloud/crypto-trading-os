
import requests
def binance_price(symbol="BTCUSDT"):
    url=f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    return requests.get(url,timeout=10).json()
