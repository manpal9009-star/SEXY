import yfinance as yf

class SovereignSniper:
    def __init__(self, ticker, budget):
        self.ticker = ticker
        self.budget = budget
        self.in_position = False
        self.entry_price = 0

    def get_market_data(self):
        # This function works anywhere in the world with internet
        data = yf.Ticker(self.ticker).history(period="1d", interval="1m")
        return data

    def calculate_rsi(self, data):
        change = data['Close'].diff()
        gain = change.where(change > 0, 0).rolling(window=14).mean()
        loss = -change.where(change < 0, 0).rolling(window=14).mean()
        return 100 - (100 / (1 + (gain / loss)))

    def execute_logic(self):
        data = self.get_market_data()
        rsi = self.calculate_rsi(data).iloc[-1]
        price = data['Close'].iloc[-1]
        
        # Institutional Filter: RSI < 25 (Extreme survival entry)
        if rsi < 25 and not self.in_position:
            self.buy(price)
        elif self.in_position:
            self.check_exit(price)

    def buy(self, price):
        print(f"ALGORITHM EXECUTION: Buying {self.ticker} at {price}")
        self.entry_price = price
        self.in_position = True

    def check_exit(self, price):
        profit = (price - self.entry_price) / self.entry_price
        if profit >= 0.02 or profit <= -0.01:
            print(f"ALGORITHM EXECUTION: Selling {self.ticker}. P/L: {profit*100:.2f}%")
            self.in_position = False

# TO RUN THE ENGINE:
# bot = SovereignSniper("TSLA", 1000)
# bot.execute_logic()