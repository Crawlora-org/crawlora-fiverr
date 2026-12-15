# Fiverr clients for Crawlora

Official Crawlora client packages for the hosted Fiverr API. Access 3 API endpoints covering freelance gig search, gig details, and public seller profiles from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Fiverr locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Fiverr or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/fiverr`](javascript/README.md)
- Python: [`crawlora-fiverr`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-fiverr`](go.mod)
- Ruby: [`crawlora-fiverr`](ruby/README.md)
- Java: [`net.crawlora:crawlora-fiverr:0.1.0`](java/README.md)
- PHP: [`crawlora/fiverr`](php/README.md)
- Rust: [`crawlora-fiverr`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 3 selected public Fiverr API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fiverr/gig/{username}/{slug}` | `fiverr-gig` | Get Fiverr gig detail |
| `GET` | `/fiverr/search` | `fiverr-search` | Search Fiverr gigs |
| `GET` | `/fiverr/seller/{username}` | `fiverr-seller` | Get Fiverr seller profile |

## License

MIT. See [LICENSE](LICENSE).
