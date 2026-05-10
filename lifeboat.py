from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
import yfinance as yf
import time
from datetime import datetime

# 1. SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

# WE USE THE YAHOO NICKNAMES HERE (With the hyphen -)
watchlist = ["BTC-USD", "ETH-USD", "SOL-USD"]

def get_crypto_stats(symbol):
    try:
        # Pinging Yahoo with the correct hyphen name
        data = yf.Ticker(symbol).history(period="1d", interval="1m")
        if len(data) < 21: return None, None, None
        
        # RSI Math
        change = data['Close'].diff()
        gain = change.where(change > 0, 0).rolling(window=14).mean()
        loss = -change.where(change < 0, 0).rolling(window=14).mean()
        rsi = (100 - (100 / (1 + (gain / loss)))).iloc[-1]
        
        # Speed Math
        ma9 = data['Close'].tail(9).mean()
        ma20 = data['Close'].tail(20).mean()
        speed = "FAST" if ma9 > ma20 else "SLOW"
        
        return data['Close'].iloc[-1], rsi, speed
    except Exception as e:
        print(f"Data Fetch Error for {symbol}: {e}")
        return None, None, None

print(f"--- 🏛️ MANPAL'S SOVEREIGN LIFEBOAT (FIXED) ---")

while True:
    try:
        positions = client.get_all_positions()
        
        for ticker in watchlist:
            # ALPACA TRANSLATION: Alpaca likes names without the hyphen
            alpaca_ticker = ticker.replace("-", "") 
            
            owned = any(p.symbol == alpaca_ticker for p in positions)
            
            if not owned:
                price, rsi, speed = get_crypto_stats(ticker)
                if price is None: continue
                
                print(f"HUNTING {ticker:<8} | Price: ${price:>9.2f} | RSI: {rsi:4.1f} | {speed}")

                if rsi < 30 and speed == "FAST":
                    print(f"🚨 SIGNAL! Buying {alpaca_ticker}...")
                    qty = 100 / price 
                    
                    buy_order = MarketOrderRequest(
                        symbol=alpaca_ticker, qty=round(qty, 4), side=OrderSide.BUY, time_in_force=TimeInForce.GTC
                    )
                    client.submit_order(buy_order)
                    print(f"✅ BOUGHT {alpaca_ticker}. Protecting capital.")
            
            else:
                # Monitoring the 'No-Hyphen' symbol in Alpaca
                pos = [p for p in positions if p.symbol == alpaca_ticker][0]
                entry = float(pos.avg_entry_price)
                curr = float(pos.current_price)
                pl = (curr - entry) / entry
                print(f"🛡️ SHIELD ACTIVE: {alpaca_ticker} | P/L: {pl*100:+.2f}%")

                if pl >= 0.02 or pl <= -0.01:
                    client.close_position(alpaca_ticker)

        time.sleep(60)
    except Exception as e:
        print(f"!! SYSTEM GLITCH: {e}")
        time.sleep(10)