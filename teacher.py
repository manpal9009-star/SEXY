from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
import yfinance as yf
import time

# 1. SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

watchlist = ["TSLA", "NVDA", "GOOGL", "AMD"]

def get_confirmed_stats(ticker):
    print(f"  [Data] Fetching {ticker} from Yahoo...")
    data = yf.Ticker(ticker).history(period="1d", interval="1m")
    if data.empty: return None, None, None, None
    
    change = data['Close'].diff()
    gain = change.where(change > 0, 0).rolling(window=14).mean()
    loss = -change.where(change < 0, 0).rolling(window=14).mean()
    rsi = (100 - (100 / (1 + (gain / loss)))).iloc[-1]
    
    avg_vol = data['Volume'].tail(20).mean()
    curr_vol = data['Volume'].iloc[-1]
    
    return data['Close'].iloc[-1], rsi, curr_vol, avg_vol

print("--- 🦾 MANPAL'S TALKATIVE SNIPER ---")

while True:
    try:
        print(f"\n--- New Scan Cycle: {time.strftime('%H:%M:%S')} ---")
        positions = client.get_all_positions()
        
        for ticker in watchlist:
            owned = any(p.symbol == ticker for p in positions)
            
            if not owned:
                price, rsi, vol, vol_avg = get_confirmed_stats(ticker)
                if price is None: continue
                
                print(f"  {ticker:<5} | RSI: {rsi:.1f} | Vol: {vol:.0f} (Avg: {vol_avg:.0f})")

                if rsi < 30 and vol > (vol_avg * 1.2): 
                    print(f"  🚨 BUY TRIGGERED for {ticker}!")
                    order = MarketOrderRequest(symbol=ticker, qty=1, side=OrderSide.BUY, time_in_force=TimeInForce.GTC)
                    client.submit_order(order)
            else:
                # --- NEW: MONITORING THE HOLDING ---
                pos = [p for p in positions if p.symbol == ticker][0]
                entry = float(pos.avg_entry_price)
                curr = float(pos.current_price)
                pl = (curr - entry) / entry
                
                print(f"  💰 HOLDING {ticker:<5} | P/L: {pl*100:+.2f}%")

                # The Shield: Sell at 2% Profit or 1% Loss
                if pl >= 0.02 or pl <= -0.01:
                    print(f"  🎯 EXIT TRIGGERED for {ticker}. Closing position.")
                    client.close_position(ticker)

        print("--- Cycle Complete. Waiting 60 seconds... ---")
        time.sleep(60)
        
    except Exception as e:
        print(f"!! ERROR: {e}")
        time.sleep(10)