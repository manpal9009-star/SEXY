from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

# 1. SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

# 2. CHOOSE YOUR TARGET
ticker = "SOLUSD" # Or change to BTCUSD
amount_to_spend = 100 # Risking 10% of your $1,000

print(f"--- 🏹 CEO MANUAL TRIGGER: {ticker} ---")

try:
    # Fetch price to calculate quantity
    # (Simplified for the manual trigger)
    order = MarketOrderRequest(
        symbol=ticker, 
        notional=amount_to_spend, # This spends exactly $100
        side=OrderSide.BUY, 
        time_in_force=TimeInForce.GTC
    )
    client.submit_order(order)
    print(f"✅ SUCCESS! CEO bought $100 of {ticker}.")
except Exception as e:
    print(f"❌ Error: {e}")