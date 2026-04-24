import sys

import click

from .client import fetch_listings
from .display import show_listings

CONDITIONS = [
    "all",
    "brand-new",
    "mint",
    "excellent",
    "very-good",
    "good",
    "fair",
    "poor",
    "non-functioning",
]


@click.command()
@click.option("--max-price", "-p", default=200.0, show_default=True, help="Maximum price in USD.")
@click.option("--query", "-q", default="electric guitar", show_default=True, help="Search query (e.g. 'acoustic guitar', 'fender stratocaster').")
@click.option(
    "--condition",
    "-k",
    default="all",
    show_default=True,
    type=click.Choice(CONDITIONS),
    help="Listing condition filter.",
)
@click.option("--limit", "-l", default=25, show_default=True, help="Maximum number of results to return.")
@click.option(
    "--sort",
    "-s",
    default="relevance",
    show_default=True,
    type=click.Choice(["relevance", "price_asc", "price_desc", "newest"]),
    help="Sort order.",
)
def main(max_price: float, query: str, condition: str, limit: int, sort: str) -> None:
    """Search Reverb for cheap guitars."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    conditions = [] if condition == "all" else [condition]
    sort_param = None if sort == "relevance" else sort

    try:
        listings = fetch_listings(max_price, query, conditions, limit, sort_param)
        show_listings(listings)
    except KeyError:
        raise click.ClickException("REVERB_API_KEY is not set. Copy .env.example to .env and add your token.")
    except Exception as e:
        raise click.ClickException(str(e))
