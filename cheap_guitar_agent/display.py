from rich.console import Console
from rich.table import Table


def show_listings(listings: list[dict]) -> None:
    console = Console()

    if not listings:
        console.print("[yellow]No listings found matching your criteria.[/yellow]")
        return

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("#", style="dim", justify="right", width=3)
    table.add_column("Title", style="white", max_width=50)
    table.add_column("Price", style="green", justify="right")
    table.add_column("Condition", style="yellow")

    urls = []
    for i, listing in enumerate(listings, start=1):
        title = listing.get("title", "N/A")
        price = listing.get("price", {}).get("display", "N/A")
        condition = listing.get("condition", {}).get("display_name", "N/A")
        url = listing.get("_links", {}).get("web", {}).get("href", "N/A")
        table.add_row(str(i), title, price, condition)
        urls.append((i, url))

    console.print(table)
    console.print(f"\n[dim]{len(listings)} listing(s) found[/dim]\n")

    for i, url in urls:
        console.print(f"[dim]{i:>2}.[/dim] [blue]{url}[/blue]")
