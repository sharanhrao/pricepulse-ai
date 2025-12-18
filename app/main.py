import sys
from app.scraper import get_price
from app.database import insert_price, get_all_prices
from app.plotter import plot_price_history

def track_price(url):
    product_name = "Tracked Product"
    price = get_price(url)

    if price is not None:
        insert_price(product_name, price)
        print(f"Price scraped and saved: {price}")
    else:
        print("Failed to fetch price.")

def show_history():
    prices = get_all_prices()
    print("\nPrice history:\n")
    for product, price, timestamp in prices:
        print(f"{product} | {price} | {timestamp}")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python3 app/main.py track <url>")
        print("  python3 app/main.py history")
        print("  python3 app/main.py plot")
        return

    command = sys.argv[1]

    if command == "track":
        if len(sys.argv) < 3:
            print("Error: URL missing")
            return
        track_price(sys.argv[2])

    elif command == "history":
        show_history()

    elif command == "plot":
        plot_price_history()

    else:
        print("Unknown command")

if __name__ == "__main__":
    main()