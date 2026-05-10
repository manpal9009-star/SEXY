from alpaca.trading.client import TradingClient
import yfinance as yf
import time
from datetime import datetime

# 1. SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

watchlist = ["TSLA", "NVDA", "GOOGL", "AMD"]

print(f"--- 🛰️ WAR-ROOM DASHBOARD V5 (MA20 ADDED) ---")

while True:
    try:
        now = datetime.now().strftime("%H:%M:%S")
        print(f"\n--- MARKET REPORT AT {now} ---")
        # Added MA20 column
        print(f"{'TICKER':<8} | {'PRICE':<8} | {'RSI':<5} | {'MA20':<8} | {'TREND':<8} | {'P/L %':<8}")
        print("-" * 70)

        all_pos = client.get_all_positions()

        for ticker in watchlist:
            data = yf.Ticker(ticker).history(period="2d", interval="1m")
            if data.empty: continue
            
            price = data['Close'].iloc[-1]
            
            # MATH 1: RSI
            change = data['Close'].diff()
            gain = change.where(change > 0, 0).rolling(window=14).mean()
            loss = -change.where(change < 0, 0).rolling(window=14).mean()
            rsi = (100 - (100 / (1 + (gain / loss)))).iloc[-1]
            
            # MATH 2: MA20 (Short Term)
            ma20 = data['Close'].rolling(window=20).mean().iloc[-1]
            ma20_status = "🚀" if price > ma20 else "☁️"
            
            # MATH 3: MA200 (Long Term)
            ma200 = data['Close'].rolling(window=200).mean().iloc[-1]
            trend = "☀️ BULL" if price > ma200 else "🌧️ BEAR"

            # P/L Logic
            my_pos = [p for p in all_pos if p.symbol == ticker]
            pl_display = f"{((price - float(my_pos[0].avg_entry_price))/float(my_pos[0].avg_entry_price))*100:+.2f}%" if my_pos else "IDLE"

            # PRINT ROW
            print(f"{ticker:<8} | ${price:<7.2f} | {rsi:<5.1f} | {ma20_status} ${ma20:<6.2f} | {trend:<8} | {pl_display:<8}")

        print("-" * 70)
        time.sleep(60)

    except Exception as e:
        print(f"Dashboard Error: {e}")
        time.sleep(10)