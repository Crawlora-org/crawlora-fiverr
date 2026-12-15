# Fiverr API endpoint reference and client usage

This reference lists all 3 public Fiverr API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/fiverr`, `crawlora-fiverr`, and `crawlora-fiverr` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Fiverr locally; Crawlora is independent from and not endorsed by Fiverr or its owners.

The package tracks the public API contract revision `sha256:caa6915dc49100b090f504d4dc3af727a23a080246075b1604fc9d7262f4911b` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `fiverr`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `gig` | `gig` | `fiverr.gig` | `GET /fiverr/gig/{username}/{slug}` | `username` (path, required), `slug` (path, required) | Get Fiverr gig detail |
| `search` | `search` | `fiverr.search` | `GET /fiverr/search` | `q` (query, required), `page` (query, optional) | Search Fiverr gigs |
| `seller` | `seller` | `fiverr.seller` | `GET /fiverr/seller/{username}` | `username` (path, required) | Get Fiverr seller profile |

## Client forms

- JavaScript: import `FiverrClient` (also exported as `Client`) from `@crawlora-org/fiverr`; use `new FiverrClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `FiverrClient` (also exported as `Client`) from `crawlora_fiverr`; use `with FiverrClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFiverrClient`, used with `async with` and `await`.
- Rust: add `crawlora-fiverr` with Cargo; import `Client` and the generated operation parameter struct, then call `client.fiverr.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
