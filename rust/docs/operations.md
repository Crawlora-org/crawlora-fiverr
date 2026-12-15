# Crawlora Fiverr Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `3`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fiverr | `fiverr.gig` | `fiverr-gig` | `GET /fiverr/gig/{username}/{slug}` | `username` (path String required)<br>`slug` (path String required) | `ApiKeyAuth` | `FiverrGigResponse` |  |
| fiverr | `fiverr.search` | `fiverr-search` | `GET /fiverr/search` | `q` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `FiverrSearchResponse` |  |
| fiverr | `fiverr.seller` | `fiverr-seller` | `GET /fiverr/seller/{username}` | `username` (path String required) | `ApiKeyAuth` | `FiverrSellerResponse` |  |
