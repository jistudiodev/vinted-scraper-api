/** Zero-dependency Node.js 18+ client for JiStudio Vinted Marketplace Scraper on Apify. */
export const ACTOR_ID = "jistudio~vinted-scraper";
const APIFY_API_BASE = "https://api.apify.com/v2";

export class VintedScraperClient {
  constructor(apifyToken = process.env.APIFY_TOKEN) {
    if (!apifyToken) {
      throw new Error("Missing APIFY_TOKEN. Pass token to constructor or set APIFY_TOKEN env var.");
    }
    this.apifyToken = apifyToken;
  }

  async runSync(input, { memoryMb = 256, timeoutMs = 120000 } = {}) {
    const url = `${APIFY_API_BASE}/acts/${ACTOR_ID}/run-sync-get-dataset-items?token=${encodeURIComponent(this.apifyToken)}&memory=${memoryMb}`;
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(input),
      signal: AbortSignal.timeout(timeoutMs),
    });
    if (!res.ok) {
      throw new Error(`Apify API HTTP ${res.status}: ${(await res.text()).slice(0, 300)}`);
    }
    return res.json();
  }

  searchItems({ country = "uk", searchText = "nike dunk", sortBy = "newest_first", minPrice, maxPrice, maxItems = 20 } = {}) {
    return this.runSync({
      mode: "search_items",
      country,
      searchText,
      sortBy,
      ...(minPrice !== undefined ? { minPrice } : {}),
      ...(maxPrice !== undefined ? { maxPrice } : {}),
      maxItems,
    });
  }

  getItemDetail({ itemUrls, country = "uk", includeSellerProfile = true }) {
    return this.runSync({ mode: "item_detail", country, itemUrls, includeSellerProfile });
  }

  getSellerWardrobe({ sellerIds, country = "uk", maxItems = 40 }) {
    return this.runSync({ mode: "seller_wardrobe", country, sellerIds, maxItems });
  }
}
