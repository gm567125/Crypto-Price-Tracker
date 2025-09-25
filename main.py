import os
import requests
from dotenv import load_dotenv

load_dotenv()


print("\n------------ Welcome to Crypto Price Tracker -----------\n")
print("📋 How to track a token:")
print("   Step 1: Enter the blockchain name (ethereum, solana, etc.)")
print("   Step 2: Enter the token's contract address")
print("\n💡 Tip: Find contract addresses on Etherscan or CoinGecko")
print("\nEnter 'quit' to exit the program")
print("\n--------------------------------------------------------\n")

def token_tracker():
    while True:
        chain = input("\nEnter chain: ").lower().strip()
        if chain in ["q", "quit"]:
            break

        contract_address = input("Enter token address: ").lower().strip()
        if contract_address in ["q", "quit"]:
            break
    

        url = f"https://api.coingecko.com/api/v3/simple/token_price/{chain}?contract_addresses={contract_address}&vs_currencies=usd"

        response = requests.get(url)
        data = response.json()
        if response.status_code == 200:
            if data:
                print("\n---------- Token Price Information ---------\n")
                token_key = list(data.keys())[0]
                price = data[token_key]["usd"]
                print(f"the price of '{token_key}' is : ${price}")
                print("\n" + "-" * 50 + "\n")
            else:
                print("Token found but no price data available")
        else:
            print(f"Error {response.status_code}: No token by that address found")
      

token_tracker()