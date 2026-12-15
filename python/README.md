# crawlora-fiverr — Fiverr API client for Python

Python client for Crawlora's hosted Fiverr API. It exposes 3 API endpoints covering freelance gig search, gig details, and public seller profiles. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-homepage); the package does not run a browser or scrape
Fiverr locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Fiverr or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-pricing)

## Install

```sh
python -m pip install crawlora-fiverr
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_fiverr import FiverrClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FiverrClient(api_key=api_key) as client:
    result_1 = client.search(q='logo design')
    print(result_1)
    result_2 = client.gig(username='inshape_studio', slug='do-modern-minimalist-logo-design-for-your-business')
    print(result_2)
```

The package also exports `Client` as an alias for `FiverrClient`. Operation
methods are available directly in snake_case and through the `fiverr`
group. The async package client is `AsyncFiverrClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_fiverr import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='logo design')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/examples/python.py) for a complete usage example.

## Supported Fiverr API endpoints

This package exposes every route below through direct snake_case methods and the `fiverr` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fiverr/gig/{username}/{slug}` | `fiverr-gig` | Get Fiverr gig detail |
| `GET` | `/fiverr/search` | `fiverr-search` | Search Fiverr gigs |
| `GET` | `/fiverr/seller/{username}` | `fiverr-seller` | Get Fiverr seller profile |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
