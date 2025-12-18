import matplotlib.pyplot as plt
from datetime import datetime
from app.database import get_all_prices

def plot_price_history():
    data = get_all_prices()

    if not data:
        print("No price data available to plot.")
        return

    timestamps = []
    prices = []

    for product, price, timestamp in data:
        timestamps.append(datetime.fromisoformat(timestamp))
        prices.append(price)

    plt.figure()
    plt.plot(timestamps, prices, marker='o')
    plt.xlabel("Time")
    plt.ylabel("Price")
    plt.title("Price History")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()