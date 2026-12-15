import os

from crawlora_fiverr import FiverrClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FiverrClient(api_key=api_key) as client:
    search = client.search(q='logo design')
    print('search', search)
    seller = client.seller(username='inshape_studio')
    print('seller', seller)
