import ccxt
import pandas as pd
import time
from datetime import datetime

# --- ROOM 1: SETTINGS ---
cryptos = ["BTC/USDT", "ETH/USDT", "SOL/USDT"]
exchange = ccxt.binance()

# --- ROOM 2: THE TOOL SHED (Functions) ---
def get_crypto_analysis(symbol):
    try:
        # Fetch 100 minutes of data (institutional standard)
        bars = exchange.fetch_ohlcv(symbol, timeframe='1m', limit=100)
        df = pd.DataFrame(bars, columns=['t', 'o', 'h', 'l', 'c', 'v'])
        
        # 1. RSI MATH (The Mood)
        change = df['c'].diff()
        gain = change.where(change > 0, 0).rolling(window=14).mean()
        loss = -change.where(change < 0, 0).rolling(window=14).mean()
        rsi = (100 - (100 / (1 + (gain / loss)))).iloc[-1]
        
        # 2. MOVING AVERAGE MATH (The Speed)
        ma9 = df['c'].tail(9).mean()
        ma20 = df['c'].tail(20).mean()
        
        # 3. 24H MOVE (The Context)
        ticker = exchange.fetch_ticker(symbol)
        move_24h = ticker['percentage']
        price = ticker['last']
        
        return price, rsi, ma9, ma20, move_24h
    except Exception as e:
        return None

# --- ROOM 3: THE FACTORY FLOOR (Execution) ---
print(f"--- 🏛️ MANPAL QUANT: SOVEREIGN LIFEBOAT ACTIVE ---")
print(f"Goal: £100/Day | Mode: 24/7 Crypto Pulse")

while True:
    try:
        now = datetime.now().strftime("%H:%M:%S")
        print(f"\n--- GLOBAL SCAN AT {now} ---")
        print(f"{'TICKER':<10} | {'PRICE':<10} | {'RSI':<5} | {'SPEED':<7} | {'24H':<8} | {'SIGNAL'}")
        print("-" * 75)

        for ticker in cryptos:
            stats = get_crypto_analysis(ticker)
            if not stats: continue
            
            price, rsi, ma9, ma20, move_24h = stats
            
            # THE LOGIC ENGINE
            speed = "⚡ FAST" if ma9 > ma20 else "🐌 SLOW"
            move_icon = "🚀" if move_24h > 0 else "📉"
            
            # THE SOVEREIGN SIGNAL
            if rsi < 30 and speed == "⚡ FAST":
                signal = "🎯 SNIPER ENTRY (Bounce)"
            elif rsi > 75:
                signal = "⚠️ DANGER (Exhausted)"
            elif rsi < 20:
                signal = "🚨 EMERGENCY BUY (Blood)"
            else:
                signal = "😴 Neutral"

            # THE OUTPUT
            print(f"{ticker:<10} | ${price:>9.2f} | {rsi:>5.1f} | {speed:<7} | {move_24h:>+6.2f}%{move_icon} | {signal}")

        time.sleep(30) # High-frequency 30-second heartbeats

    except Exception as e:
        print(f"!! System Glitch: {e}")
        time.sleep(10)