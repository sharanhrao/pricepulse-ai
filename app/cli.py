import sys
from app.scraper import get_price
from app.database import (
    init_db,
    add_product,
    get_product,
    insert_price,
    get_prices_for_product,
)
from app.intelligence import buy_hold_wait


def add(slug, name, url):
    init_db()
    add_product(slug, name, url)
    print(f"Product '{name}' added with id '{slug}'")


def track(slug):
    product = get_product(slug)
    if not product:
        print("Product not found")
        return

    name, url = product
    price = get_price(url)

    if price is not None:
        insert_price(slug, price)
        print(f"{name} → price saved: {price}")
    else:
        print("Failed to fetch price")


def history(slug):
    data = get_prices_for_product(slug)
    if not data:
        print("No price data")
        return

    for price, timestamp in data:
        print(f"{slug} | {price} | {timestamp}")


def decision(slug):
    result, reason = buy_hold_wait(slug)
    print(f"\n📊 Decision for {slug}: {result}")
    print(f"Reason: {reason}")


def main():
    if len(sys.argv) < 2:
        print("Commands:")
        print("  add <slug> <name> <url>")
        print("  track <slug>")
        print("  history <slug>")
        print("  decision <slug>")
        return

    cmd = sys.argv[1]

    if cmd == "add" and len(sys.argv) == 5:
        add(sys.argv[2], sys.argv[3], sys.argv[4])

    elif cmd == "track" and len(sys.argv) == 3:
        track(sys.argv[2])

    elif cmd == "history" and len(sys.argv) == 3:
        history(sys.argv[2])

    elif cmd == "decision" and len(sys.argv) == 3:
        decision(sys.argv[2])

    else:
        print("Invalid command or arguments")


if __name__ == "__main__":
    main()