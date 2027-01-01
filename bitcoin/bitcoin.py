import sys
import requests

def main():

    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")


    try:
        bitcoins = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    
    api_key = "YourApiKeyHere"
    url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={api_key}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        price = float(data["data"]["priceUsd"])
        total_cost = bitcoins * price
        print(f"${total_cost:,.4f}")
    except requests.RequestException:
        sys.exit("Error fetching Bitcoin price")

if __name__ == "__main__":
    main()
