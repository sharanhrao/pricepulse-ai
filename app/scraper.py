import requests
from bs4 import BeautifulSoup
import re

def get_price(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        price_tag = soup.find("p", class_="price_color")
        if not price_tag:
            raise ValueError("Price element not found")

        price_text = price_tag.text.strip()

        # Extract numeric value (handles encoding issues)
        match = re.search(r"[\d.]+", price_text)
        if not match:
            raise ValueError(f"Could not parse price: {price_text}")

        price = float(match.group())

        return price

    except Exception as e:
        print("Parsing error:", e)
        return None