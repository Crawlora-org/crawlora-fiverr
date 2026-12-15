# Crawlora Fiverr API client for PHP (`crawlora/fiverr`)

This PHP package calls Crawlora's hosted Fiverr API at `https://api.crawlora.net/api/v1`. It exposes 3 endpoints covering freelance gig search, gig details, and public seller profiles. It does not call or scrape Fiverr directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-pricing)

## Install

```sh
composer require crawlora/fiverr
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Fiverr\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("fiverr-search", ['q' => 'logo design']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 3 API operations.

## Supported Fiverr API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fiverr/gig/{username}/{slug}` | `fiverr-gig` | Get Fiverr gig detail |
| `GET` | `/fiverr/search` | `fiverr-search` | Search Fiverr gigs |
| `GET` | `/fiverr/seller/{username}` | `fiverr-seller` | Get Fiverr seller profile |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fiverr-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-fiverr). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-fiverr/blob/main/docs/usage.md).
