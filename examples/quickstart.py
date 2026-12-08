import os
from python.vinted_client import VintedScraperClient

client = VintedScraperClient(apify_token=os.environ["APIFY_TOKEN"])
items = client.search_items(country="uk", search_text="nike dunk", min_price=15, max_price=90, max_items=10)
for it in items[:5]:
    print(f"[{it.get('country')}] {it.get('title')} | {it.get('price')} {it.get('currency')} (total {it.get('totalPrice')}) | {it.get('url')}")
