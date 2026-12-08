# Vinted Marketplace Scraper API & SDK (18+ Countries · Zero Proxy)

<div align="center">

<a href="https://apify.com/jistudio/vinted-scraper">
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/vinted-actor-icon-512.png" width="128" height="128" alt="Vinted Marketplace Scraper" />
</a>

**Extract Vinted listings, buyer protection fees, sizes, conditions, HD photos, full item descriptions, seller wardrobes, and brand directories across 18+ EU, UK, US & AU countries — zero proxy or login required.**

[![Run on Apify Store](https://img.shields.io/badge/Apify%20Actor-jistudio%2Fvinted--scraper-00C853?style=for-the-badge)](https://apify.com/jistudio/vinted-scraper)
[![CI](https://github.com/jistudiodev/vinted-scraper-api/actions/workflows/ci.yml/badge.svg)](https://github.com/jistudiodev/vinted-scraper-api/actions/workflows/ci.yml)

</div>

---

## Why Developers Use This Kit

- **18+ Markets Out of the Box**: `uk`, `fr`, `de`, `es`, `it`, `nl`, `pl`, `us`, `be`, `pt`, `at`, `cz`, `se`, `dk`, `fi`, `ie`, `au`, `lt`, `hu`, `sk`, `ro`, `hr`, `gr`, `lu` with native local currency (`GBP`, `EUR`, `USD`, `PLN`, `SEK`, `DKK`, `CZK`, `HUF`).
- **True Total Checkout Math**: Captures listing `price`, buyer protection `serviceFee`, and exact `totalPrice`.
- **Zero-Proxy & Ultra Lightweight**: Runs at **256 MB RAM** (`~50–80 MB` peak) in **2–5 seconds** — `$0` actor start fee, Pay-Per-Event from `$2.00 -> $1.30 / 1,000` results with Apify Store discounts.
- **5 Built-In Modes**: `search_items`, `item_detail`, `seller_wardrobe`, `brand_search`, and `auto_start_urls`.

---

## Quickstart

### 1. Python (Zero Dependencies)

```bash
export APIFY_TOKEN="YOUR_APIFY_TOKEN"
python examples/quickstart.py
```

```python
from python.vinted_client import VintedScraperClient

client = VintedScraperClient()
items = client.search_items(
    country="uk",
    search_text="nike dunk",
    min_price=15,
    max_price=90,
    sort_by="newest_first",
    max_items=20,
)
print(items[0]["title"], items[0]["totalPrice"], items[0]["currency"])
```

### 2. Node.js 18+ (Zero Dependencies)

```bash
export APIFY_TOKEN="YOUR_APIFY_TOKEN"
node examples/quickstart.mjs
```

### 3. Ready-to-Import n8n Deal Monitor

Import [`workflows/n8n-vinted-deal-monitor.json`](./workflows/n8n-vinted-deal-monitor.json) into **n8n**, add `APIFY_TOKEN` + `ALERT_WEBHOOK_URL` env vars, and receive instant alerts when new under-budget listings drop on Vinted UK/EU.

---

## Public One-Click Tasks on Apify Store
- **Vinted UK Sneakers & Streetwear Deals**: [`scrape-vinted-uk-sneakers-deals`](https://apify.com/jistudio/vinted-scraper)
- **Vinted EU Vintage Fashion (FR / DE / ES)**: [`scrape-vinted-eu-vintage-fashion`](https://apify.com/jistudio/vinted-scraper)

---

## Companion Links
- **Live Actor**: https://apify.com/jistudio/vinted-scraper
- **All JiStudio Scrapers & MCP Hub**: https://github.com/jistudiodev · https://github.com/jistudiodev
- **License**: MIT — Independent data wrapper; not affiliated with Vinted UAB.
