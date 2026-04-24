import os

import requests
from dotenv import load_dotenv

load_dotenv()

REVERB_API_BASE = "https://api.reverb.com/api"


def fetch_listings(max_price: float, query: str, conditions: list[str], limit: int, sort: str | None) -> list[dict]:
    token = os.environ["REVERB_API_KEY"]

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/hal+json",
        "Accept-Version": "3.0",
        "X-Display-Currency": "USD",
    }

    params: dict = {
        "query": query,
        "price_max": max_price,
        "per_page": min(limit, 50),
    }

    if conditions:
        params["condition_slugs[]"] = conditions

    if sort:
        params["sort"] = sort

    response = requests.get(f"{REVERB_API_BASE}/listings", headers=headers, params=params)
    response.raise_for_status()

    listings = response.json().get("listings", [])
    listings = [l for l in listings if float(l.get("price", {}).get("amount", 0)) <= max_price]

    if sort == "price_asc":
        listings.sort(key=lambda l: float(l.get("price", {}).get("amount", 0)))
    elif sort == "price_desc":
        listings.sort(key=lambda l: float(l.get("price", {}).get("amount", 0)), reverse=True)

    return listings[:limit]
