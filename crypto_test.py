from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOrdersRequest
import time

# 1. YOUR VAULT
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

# 2. THE CRYPTO CHECK
# Alpaca uses "BTC/USD" for Bitcoin
ticker = "BTC/USD"

print(f"--- 🚀 ALPACA CRYPTO CHECK: {ticker} ---")
try:
    # This checks if Alpaca is ready to trade Bitcoin for you
    asset = client.get_asset(ticker)
    if asset.tradable:
        print(f"✅ SUCCESS! Your Alpaca account is ready for {ticker}.")
        print("You can use your Sniper logic here 24/7.")
    else:
        print(f"❌ {ticker} is not tradable in your region yet.")
except Exception as e:
    print(f"Glitch: {e}")