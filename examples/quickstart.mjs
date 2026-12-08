import { VintedScraperClient } from "../node/index.mjs";

const client = new VintedScraperClient(process.env.APIFY_TOKEN);
const items = await client.searchItems({ country: "fr", searchText: "carhartt", minPrice: 10, maxPrice: 80, maxItems: 10 });
for (const item of items.slice(0, 5)) {
  console.log(`${item.title} | ${item.price} ${item.currency} (total: ${item.totalPrice}) | ${item.url}`);
}
