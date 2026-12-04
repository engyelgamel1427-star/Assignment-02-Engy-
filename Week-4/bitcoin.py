import sys
import requests
if len(sys.argv) !=2:
    sys.exit("Missing command-line argument")
try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

API_KEY = "YOUR_API_KEY"  # Replace with your actual API key
url = f"https://api.exchangerate-api.com/v4/latest/USD"
try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    price = float(data["data"]["priceUsd"])  
except (requests.RequestException, KeyError, ValueError, TypeError) :
    sys.exit("Error fetching Bitcoin price ")

cost = n * price
print(f"${cost:,.4f}")
    
