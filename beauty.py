import requests
from bs4 import BeautifulSoup

def hunt_and_propose():
    url = "https://pythonjobs.github.io/"
    print(f"--- 🕵️ MANPAL'S JOB SNIPER: GENERATING PROPOSAL ---")
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Get the first real job title
    jobs = soup.find_all('h1')
    best_job = jobs[1].text.strip() # Selecting 'Strats Python Developer'
    
    print(f"TARGET JOB: {best_job}")
    print("-" * 30)
    
    # THE SOVEREIGN PROPOSAL (The Script for you to copy)
    proposal = f"""
    SUBJECT: Python Quant Developer for {best_job}
    
    Hi, I saw your post for a {best_job}. 
    I specialize in automated trading systems and API integrations. 
    I have built:
    1. A multi-terminal RSI Sniper with Alpaca API.
    2. A Live 24/7 Crypto Pulse Monitor using CCXT.
    3. Custom risk-management shields (House Money Mode).
    
    I can build your automation script quickly and efficiently. 
    Let me know when you are free to discuss.
    """
    
    print(proposal)

hunt_and_propose()