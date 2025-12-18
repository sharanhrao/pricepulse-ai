from app.database import get_prices_for_product


def buy_hold_wait(slug):
    data = get_prices_for_product(slug)

    if len(data) < 3:
        return "HOLD", "Not enough data to decide"

    prices = [price for price, _ in data]

    current_price = prices[-1]
    avg_price = sum(prices) / len(prices)

    if current_price <= avg_price * 0.95:
        return "BUY", f"{current_price:.2f} is well below avg {avg_price:.2f}"
    elif current_price >= avg_price * 1.05:
        return "WAIT", f"{current_price:.2f} is above avg {avg_price:.2f}"
    else:
        return "HOLD", f"{current_price:.2f} is near avg {avg_price:.2f}"