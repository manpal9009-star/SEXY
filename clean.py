from alpaca.trading.client import TradingClient

# SETUP
API_KEY = "PKI2R6E7QELBFB7PKXGM6W6QYI"
SECRET_KEY = "AuxuaHctz6SqfeDU5MkbErGuAtnT5p8JENvSrTVZsw5Q"
client = TradingClient(API_KEY, SECRET_KEY, paper=True)

print("--- 🔨 THE SUPER HAMMER CLEANUP ---")

try:
    # STEP 1: Kill all pending orders (The Keys)
    print("Step 1: Canceling all pending orders...")
    client.cancel_orders()
    
    # Wait 2 seconds for the server to process
    import time
    time.sleep(2)

    # STEP 2: Kill all positions (The Car)
    print("Step 2: Closing all open positions...")
    client.close_all_positions(cancel_orders=True)
    
    print("\n✅ TOTAL WIPEOUT SUCCESSFUL.")
    print("Your account should now be 100% Cash ($100,000).")

except Exception as e:
    print(f"❌ Error during cleanup: {e}")