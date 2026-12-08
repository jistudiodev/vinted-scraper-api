"""Zero-dependency Python client for JiStudio Vinted Marketplace Scraper on Apify."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


ACTOR_ID = "jistudio~vinted-scraper"
APIFY_API_BASE = "https://api.apify.com/v2"


class VintedScraperClient:
    """Thin, zero-dependency synchronous wrapper around jistudio/vinted-scraper."""

    def __init__(self, apify_token: str | None = None, timeout: int = 120) -> None:
        self.apify_token = apify_token or os.environ.get("APIFY_TOKEN") or ""
        if not self.apify_token:
            raise ValueError("Missing APIFY_TOKEN. Pass apify_token=... or set APIFY_TOKEN env var.")
        self.timeout = timeout

    def run_sync(self, actor_input: dict[str, Any], *, memory_mb: int = 256, limit: int | None = None) -> list[dict[str, Any]]:
        params: dict[str, Any] = {"token": self.apify_token, "memory": memory_mb}
        if limit is not None:
            params["limit"] = limit
        url = f"{APIFY_API_BASE}/acts/{ACTOR_ID}/run-sync-get-dataset-items?{urllib.parse.urlencode(params)}"
        body = json.dumps(actor_input).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Apify API HTTP {exc.code}: {detail[:300]}") from exc

    def search_items(
        self,
        *,
        country: str = "uk",
        search_text: str = "nike dunk",
        search_queries: list[str] | None = None,
        sort_by: str = "newest_first",
        min_price: float | None = None,
        max_price: float | None = None,
        brand_ids: list[str] | None = None,
        condition_ids: list[str] | None = None,
        max_items: int = 20,
    ) -> list[dict[str, Any]]:
        payload: dict[str, Any] = {
            "mode": "search_items",
            "country": country,
            "sortBy": sort_by,
            "maxItems": max_items,
        }
        if search_queries:
            payload["searchQueries"] = search_queries
        else:
            payload["searchText"] = search_text
        if min_price is not None:
            payload["minPrice"] = min_price
        if max_price is not None:
            payload["maxPrice"] = max_price
        if brand_ids:
            payload["brandIds"] = brand_ids
        if condition_ids:
            payload["conditionIds"] = condition_ids
        return self.run_sync(payload)

    def get_item_detail(self, items: list[str], *, country: str = "uk", include_seller_profile: bool = True) -> list[dict[str, Any]]:
        return self.run_sync({
            "mode": "item_detail",
            "country": country,
            "itemUrls": items,
            "includeSellerProfile": include_seller_profile,
        })

    def get_seller_wardrobe(self, sellers: list[str], *, country: str = "uk", max_items: int = 40) -> list[dict[str, Any]]:
        return self.run_sync({
            "mode": "seller_wardrobe",
            "country": country,
            "sellerIds": sellers,
            "maxItems": max_items,
        })

    def search_brands(self, brand_query: str = "nike", *, country: str = "uk", max_items: int = 15) -> list[dict[str, Any]]:
        return self.run_sync({
            "mode": "brand_search",
            "country": country,
            "searchText": brand_query,
            "maxItems": max_items,
        })
