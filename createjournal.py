from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetOrdersRequest
from alpaca.trading.enums import QueryOrderStatus
from datetime import datetime

# 1. SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

print("--- 📝 CREATING YOUR TRADING JOURNAL ---")

try:
    # 2. Ask Alpaca for all trades closed TODAY
    filter = GetOrdersRequest(status=QueryOrderStatus.CLOSED, limit=10)
    closed_orders = client.get_orders(filter)

    # 3. Open (and create) the file
    with open("trades.txt", "w") as f:
        f.write("--- MANPAL'S QUANT TRADING JOURNAL ---\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        f.write("-" * 40 + "\n")
        
        for order in closed_orders:
            # Record the details of the win/loss
            line = f"Ticker: {order.symbol} | Side: {order.side} | Qty: {order.qty} | Status: {order.status}\n"
            f.write(line)
            print(f"Recorded: {order.symbol}")

    print("\n✅ SUCCESS! 'trades.txt' has been created in your sidebar.")
    print("Go look at the list of files on the left side of VS Code.")

except Exception as e:
    print(f"Error: {e}")