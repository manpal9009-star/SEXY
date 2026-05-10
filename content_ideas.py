import yfinance as yf

for ticker in ["TSLA", "NVDA", "BTC-USD"]:
    data = yf.Ticker(ticker).history(period="1d")
    high = data['High'].max()
    low = data['Low'].min()
    # ATR (Wiggle Room)
    range_spread = high - low
    print(f"VIDEO HOOK: {ticker} has moved ${range_spread:.2f} today! High volatility = Opportunity. My bot is tracking the RSI.")