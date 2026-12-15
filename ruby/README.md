# Crawlora Fiverr API client for Ruby (`crawlora-fiverr`)

This Ruby gem calls Crawlora's hosted Fiverr API at `https://api.crawlora.net/api/v1`. It exposes 3 endpoints covering freelance gig search, gig details, and public seller profiles; it does not call or scrape Fiverr directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-pricing)

## Install

```ruby
gem "crawlora-fiverr"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/fiverr"

client = Crawlora::Fiverr::Client.new
result = client.request("fiverr-search", JSON.parse("{\"q\": \"logo design\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 3 API operations.

```ruby
client = Crawlora::Fiverr::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Fiverr API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fiverr/gig/{username}/{slug}` | `fiverr-gig` | Get Fiverr gig detail |
| `GET` | `/fiverr/search` | `fiverr-search` | Search Fiverr gigs |
| `GET` | `/fiverr/seller/{username}` | `fiverr-seller` | Get Fiverr seller profile |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-fiverr) for account setup, the API operation reference, and release history.
