# Crawlora Fiverr JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `3`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fiverr | `fiverr.gig` | `fiverr-gig` | `GET /fiverr/gig/{username}/{slug}` | `username` (path string required)<br>`slug` (path string required) | `ApiKeyAuth` | `FiverrGigResponse` |  |
| fiverr | `fiverr.search` | `fiverr-search` | `GET /fiverr/search` | `q` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `FiverrSearchResponse` |  |
| fiverr | `fiverr.seller` | `fiverr-seller` | `GET /fiverr/seller/{username}` | `username` (path string required) | `ApiKeyAuth` | `FiverrSellerResponse` |  |
