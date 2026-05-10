from alpaca.trading.client import TradingClient
from datetime import datetime

# 1. SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

print(f"--- 🚨 MASTER KILL-SWITCH ACTIVATED: CLOSING ALL TRADES 🚨 ---")

try:
    # A. Get all active positions
    positions = client.get_all_positions()
    
    if not positions:
        print("Your wallet is already empty. Nothing to sell!")
    else:
        for pos in positions:
            ticker = pos.symbol
            current_price = float(pos.current_price)
            entry_price = float(pos.avg_entry_price)
            pl_pct = ((curr