from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelFiverrSellerResponseDoc = TypedDict('ModelFiverrSellerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFiverrSellerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFiverrSellerResponse = TypedDict('ModelFiverrSellerResponse', {
    'approved_gigs_count': NotRequired[int],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'display_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'gig_ids': NotRequired[list[str]],
    'hourly_rate': NotRequired[float],
    'is_pro': NotRequired[bool],
    'is_verified': NotRequired[bool],
    'joined_at': NotRequired[str],
    'languages': NotRequired[list[str]],
    'level': NotRequired[Literal['new_seller', 'level_one_seller', 'level_two_seller', 'top_rated_seller']],
    'one_liner_title': NotRequired[str],
    'profile_image': NotRequired[str],
    'url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelFiverrSearchResponseDoc = TypedDict('ModelFiverrSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFiverrSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFiverrSearchResponse = TypedDict('ModelFiverrSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'gigs': NotRequired[list[ModelFiverrGigSummary]],
    'page': NotRequired[int],
    'query': NotRequired[str],
}, total=False)

ModelFiverrGigSummary = TypedDict('ModelFiverrGigSummary', {
    'category_id': NotRequired[int],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'is_pro': NotRequired[bool],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'seller_country': NotRequired[str],
    'seller_image': NotRequired[str],
    'seller_level': NotRequired[Literal['new_seller', 'level_one_seller', 'level_two_seller', 'top_rated_seller']],
    'seller_name': NotRequired[str],
    'seller_username': NotRequired[str],
    'starting_price': NotRequired[float],
    'sub_category_id': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFiverrGigResponseDoc = TypedDict('ModelFiverrGigResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFiverrGigResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFiverrGigResponse = TypedDict('ModelFiverrGigResponse', {
    'category_name': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'images': NotRequired[list[str]],
    'is_pro': NotRequired[bool],
    'orders_in_queue': NotRequired[int],
    'packages': NotRequired[list[ModelFiverrGigPackage]],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'seller': NotRequired[ModelFiverrGigSeller],
    'sub_category_name': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFiverrGigSeller = TypedDict('ModelFiverrGigSeller', {
    'country': NotRequired[str],
    'description': NotRequired[str],
    'display_name': NotRequired[str],
    'languages': NotRequired[list[str]],
    'level': NotRequired[Literal['new_seller', 'level_one_seller', 'level_two_seller', 'top_rated_seller']],
    'profile_image': NotRequired[str],
    'rating': NotRequired[float],
    'response_time_hours': NotRequired[int],
    'review_count': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelFiverrGigPackage = TypedDict('ModelFiverrGigPackage', {
    'delivery_days': NotRequired[int],
    'description': NotRequired[str],
    'price': NotRequired[float],
    'tier': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

FiverrGigResponse = ModelFiverrGigResponseDoc
FiverrGigParams = TypedDict('FiverrGigParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

FiverrSearchResponse = ModelFiverrSearchResponseDoc
FiverrSearchParams = TypedDict('FiverrSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

FiverrSellerResponse = ModelFiverrSellerResponseDoc
FiverrSellerParams = TypedDict('FiverrSellerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

class FiverrGroup:
    @overload
    def gig(self, **params: Unpack[FiverrGigStreamParams]) -> BinaryIO: ...
    @overload
    def gig(self, **params: Unpack[FiverrGigTextResponseParams]) -> str: ...
    @overload
    def gig(self, **params: Unpack[FiverrGigDefaultParams]) -> FiverrGigResponse: ...
    @overload
    def search(self, **params: Unpack[FiverrSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[FiverrSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[FiverrSearchDefaultParams]) -> FiverrSearchResponse: ...
    @overload
    def seller(self, **params: Unpack[FiverrSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[FiverrSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[FiverrSellerDefaultParams]) -> FiverrSellerResponse: ...

OperationId = Literal[
    'fiverr-gig',
    'fiverr-search',
    'fiverr-seller',
]

class CrawloraClient:
    fiverr: FiverrGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fiverr-gig'],
        params: FiverrGigParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FiverrGigResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fiverr-search'],
        params: FiverrSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FiverrSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fiverr-seller'],
        params: FiverrSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FiverrSellerResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['fiverr-gig'],
        params: FiverrGigParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FiverrGigResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fiverr-search'],
        params: FiverrSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FiverrSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fiverr-seller'],
        params: FiverrSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FiverrSellerResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class FiverrClient(CrawloraClient):
    def __enter__(self) -> FiverrClient: ...
    @overload
    def gig(self, **params: Unpack[FiverrGigStreamParams]) -> BinaryIO: ...
    @overload
    def gig(self, **params: Unpack[FiverrGigTextResponseParams]) -> str: ...
    @overload
    def gig(self, **params: Unpack[FiverrGigDefaultParams]) -> FiverrGigResponse: ...
    @overload
    def search(self, **params: Unpack[FiverrSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[FiverrSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[FiverrSearchDefaultParams]) -> FiverrSearchResponse: ...
    @overload
    def seller(self, **params: Unpack[FiverrSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[FiverrSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[FiverrSellerDefaultParams]) -> FiverrSellerResponse: ...

class AsyncFiverrClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFiverrClient: ...
    fiverr: _AsyncFiverrGroup
    @overload
    async def gig(self, **params: Unpack[FiverrGigStreamParams]) -> BinaryIO: ...
    @overload
    async def gig(self, **params: Unpack[FiverrGigTextResponseParams]) -> str: ...
    @overload
    async def gig(self, **params: Unpack[FiverrGigDefaultParams]) -> FiverrGigResponse: ...
    @overload
    async def search(self, **params: Unpack[FiverrSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[FiverrSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[FiverrSearchDefaultParams]) -> FiverrSearchResponse: ...
    @overload
    async def seller(self, **params: Unpack[FiverrSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[FiverrSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[FiverrSellerDefaultParams]) -> FiverrSellerResponse: ...

class _AsyncFiverrGroup:
    @overload
    async def gig(self, **params: Unpack[FiverrGigStreamParams]) -> BinaryIO: ...
    @overload
    async def gig(self, **params: Unpack[FiverrGigTextResponseParams]) -> str: ...
    @overload
    async def gig(self, **params: Unpack[FiverrGigDefaultParams]) -> FiverrGigResponse: ...
    @overload
    async def search(self, **params: Unpack[FiverrSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[FiverrSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[FiverrSearchDefaultParams]) -> FiverrSearchResponse: ...
    @overload
    async def seller(self, **params: Unpack[FiverrSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[FiverrSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[FiverrSellerDefaultParams]) -> FiverrSellerResponse: ...

FiverrGigDefaultParams = TypedDict('FiverrGigDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

FiverrGigTextResponseParams = TypedDict('FiverrGigTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

FiverrGigStreamParams = TypedDict('FiverrGigStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

FiverrSearchDefaultParams = TypedDict('FiverrSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

FiverrSearchTextResponseParams = TypedDict('FiverrSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

FiverrSearchStreamParams = TypedDict('FiverrSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

FiverrSellerDefaultParams = TypedDict('FiverrSellerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

FiverrSellerTextResponseParams = TypedDict('FiverrSellerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

FiverrSellerStreamParams = TypedDict('FiverrSellerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)
