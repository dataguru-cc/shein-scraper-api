"""SHEIN scraper API: DataGuru Python SDK example.

Runs DataGuru's SHEIN APIs and prints the JSON they return:
  - SHEIN Product Search: $0.0015 per successful request ($1.50 per 1,000)
  - SHEIN Product Details: $0.0047 per successful request ($4.70 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py shein-product-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def shein_product_search(dg):
    """SHEIN Product Search: Search SHEIN products by keyword and get titles, prices, ratings, categories, images, and product URLs."""
    return dg.call(
        "shein-product-search",
        query="dress",
    )


def shein_product_details(dg):
    """SHEIN Product Details. Finds a URL with SHEIN Product Search first (both calls are billed)."""
    results = shein_product_search(dg)
    url = first_url(results, r"https://[a-z]+\.shein\.com/[\w%./~-]+-p-\d+\.html")
    return dg.call("shein-product-details", product_url=url)


EXAMPLES = {
    "shein-product-search": shein_product_search,
    "shein-product-details": shein_product_details,
}
DEFAULT = ['shein-product-search', 'shein-product-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
