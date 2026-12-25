# SHEIN Scraper API

Scrape SHEIN with a JSON API. This repo has working Python examples for DataGuru's SHEIN scraper APIs: SHEIN Product Search and SHEIN Product Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0015 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## SHEIN APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [SHEIN Product Search](#shein-product-search) | Search SHEIN products by keyword and get titles, prices, ratings, categories, images, and product URLs. | $0.0015 | [https://dataguru.cc/apis/shein-product-search/](https://dataguru.cc/apis/shein-product-search/) |
| [SHEIN Product Details](#shein-product-details) | Get SHEIN product details including price, brand, images, variants, specifications, ratings, and breadcrumbs from a product URL or goods id. | $0.0047 | [https://dataguru.cc/apis/shein-product-details/](https://dataguru.cc/apis/shein-product-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/shein-scraper-api.git
cd shein-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py shein-product-search
```

## Examples

Every example covers all 2 SHEIN APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O shein.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### SHEIN Product Search

Search SHEIN products by keyword and get titles, prices, ratings, categories, images, and product URLs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/shein/products/search`
- Price: $0.0015 per successful request ($1.50 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/shein-product-search/
- Documentation: https://dataguru.cc/documentation/shein-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of products to return (up to 20). Default: `20`. |
| `location` | string | no | Two-letter country code used for geolocation (default US). |
| `query` | string | yes | Search keywords, e.g. "dress" or "sneakers" |

**Response fields:** `query`, `location`, `search_url`, `returned_results`, `results`, `error`, `total_results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shein/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "dress"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "dress",
  "location": "US",
  "search_url": "https://www.shein.com/pdsearch/dress/",
  "total_results": 21537,
  "returned_results": 20,
  "results": [
    {
      "position": 1,
      "product_id": "456870836",
      "title": "Solid Color Batwing Sleeve Patchwork Lightweight Semi-Sheer Elegant Party Dress, 2-In-1/Deconstructed Style, Suitable For Evening Gala, Date, Vacat...",
      "url": "https://us.shein.com/Solid-Color-Batwing-Sleeve-Patchwork-Lightweight-Semi-Sheer-Elegant-Party-Dress-2-In-1-Deconstructed-Style-Suitable-For-Evening-Gala-Date-Vacation-Back-To-School-Birthday-Party-Daily-Wear-First-Day-Of-School-p-456870836.html",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/06/11/c5/178114722328c56fa19df254427c1d22f0762510bd_thumbnail_405x552.jpg",
      "category": "Women Mini Dresses",
      "price": 46.15,
      "currency": "USD",
      "availability": "InStock",
      "condition": "NewCondition",
      "seller": "SHEIN",
      "rating": 4.74,
      "rating_count": 1001,
      "review_count": 1001
    },
    {
      "position": 2,
      "product_id": "506983167",
      "title": "Aloruh Vintage Sexy Boho New Chinese Style Brown Chinese Frog Button Print Mesh Bodycon Mini Dress Club Night Out Date Night Night Summer",
      "url": "https://us.shein.com/Aloruh-Vintage-Sexy-Boho-New-Chinese-Style-Brown-Chinese-Frog-Button-Print-Mesh-Bodycon-Mini-Dress-Club-Night-Out-Date-Night-Night-Summer-p-506983167.html",
      "image": "https://img.ltwebstatic.com/v4/j/pi/2026/06/22/cf/178210943857ac1eb0189938b6fefdaebb353e3112_thumbnail_405x552.jpg",
      "category": "Women Mini Dresses",
      "price": 59.55,
      "currency": "USD",
      "availability": "InStock",
      "condition": "NewCondition",
      "seller": "SHEIN",
      "rating": 4.61,
      "rating_count": 67,
      "review_count": 67
    },
    {
      "position": 3,
      "product_id": "579548444",
      "title": "Women's Fashion Fitted Short Satin Long Sleeve Dress, With Collar And Unique Pleated Wrap Hem, Suitable For Elegant Evening Events",
      "url": "https://us.shein.com/Women-s-Fashion-Fitted-Short-Satin-Long-Sleeve-Dress-With-Collar-And-Unique-Pleated-Wrap-Hem-Suitable-For-Elegant-Evening-Events-p-579548444.html",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/10/29/38/1793243681850ff6af851a57f934e43c0fefbcaa25_thumbnail_405x552.jpg",
      "category": "Women Short Dresses",
      "price": 95.22,
      "currency": "USD",
      "availability": "InStock",
      "condition": "NewCondition",
      "seller": "SHEIN",
      "rating": 4.19,
      "rating_count": 46,
      "review_count": 46
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SHEIN Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### SHEIN Product Details

Get SHEIN product details including price, brand, images, variants, specifications, ratings, and breadcrumbs from a product URL or goods id.

- Endpoint: `POST https://api.dataguru.cc/api/v1/shein/products/details`
- Price: $0.0047 per successful request ($4.70 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/shein-product-details/
- Documentation: https://dataguru.cc/documentation/shein-product-details/

The examples find the `product_url` with [SHEIN Product Search](#shein-product-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code used for geolocation (default US). |
| `product_url` | string | yes | Full SHEIN product URL or numeric goods id (e.g. https://us.shein.com/Avenya-Halter-Neck-Tie-Back-Sexy-Ruffle-Mini-Dress-Party-Dress-Wedding-Guest-Outfit-Night-Out-Event-Birthday-Party-p-559080414.html). |

**Response fields:** `product_id`, `product_group_id`, `sku`, `title`, `url`, `brand`, `price`, `currency`, `availability`, `description`, `color`, `colors`, `size`, `material`, `style`, `rating`, `review_count`, `main_image`, `images`, `breadcrumbs`, `specifications`, `variants`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shein/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic",
  "description": "Free Returns ✓ Free Shipping✓. Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic- Women Beachwear at SHEIN.",
  "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html",
  "product_group_id": "z2604181511562771",
  "brand": "SHEIN",
  "images": [
    "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/87/1778831474eb5764b9ec99b7d126a597dcb9df8bf6_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/12/10/c6/1796872184588e164ec0998843bb5231598b9f09b9_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/08/01/c5/17855976045fb4ab16637509e399b5ad423bd8b949_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/09/17788314703430260565e7c3eff540011c90181a62_thumbnail_900x.webp"
  ],
  "main_image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_900x.webp",
  "colors": [
    "Gold"
  ],
  "variants": [
    {
      "sku": "I0mo40b3hmku56",
      "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic - Size M",
      "size": "M",
      "price": 38.01,
      "currency": "USD",
      "availability": "InStock",
      "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html?contentIds=&goods_id=453953109&pageType=topBanner&skucode=I0mo40b3hmku56",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_405x552.jpg"
    },
    {
      "sku": "I0mo40b3h8hjkv",
      "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic - Size S",
      "size": "S",
      "price": 38.01,
      "currency": "USD",
      "availability": "InStock",
      "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html?contentIds=&goods_id=453953109&pageType=topBanner&skucode=I0mo40b3h8hjkv",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_405x552.jpg"
    },
    {
      "sku": "I7mo40b3ic1jxm",
      "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic - Size L",
      "size": "L",
      "price": 38.01,
      "currency": "USD",
      "availability": "InStock",
      "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html?contentIds=&goods_id=453953109&pageType=topBanner&skucode=I7mo40b3ic1jxm",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_405x552.jpg"
    }
  ],
  "price": 38.01,
  "currency": "USD",
  "availability": "InStock",
  "breadcrumbs": [
    {
      "name": "Women Clothing",
      "url": "https://us.shein.com/Women Clothing-c-2030.html"
    },
    {
      "name": "Women Beachwear",
      "url": "https://us.shein.com/Women Beachwear-c-2039.html"
    },
    {
      "name": "Women Cover Ups",
      "url": "https://us.shein.com/Women Cover Ups-c-2176.html"
    }
  ],
  "sku": "sz260418151156277135297",
  "color": "Gold",
  "size": "XS",
  "material": "100% Polyester, Knitwear",
  "style": "Plain",
  "rating": 4.7,
  "review_count": 1,
  "specifications": [
    {
      "name": "color",
      "value": "Gold"
    },
    {
      "name": "material",
      "value": "Knitwear"
    },
    {
      "name": "composition",
      "value": "100% Polyester"
    }
  ],
  "product_id": "453953109",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SHEIN Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
