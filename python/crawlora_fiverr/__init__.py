"""Typed Fiverr client for the Crawlora hosted API."""

from .platform import FiverrClient, AsyncFiverrClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FiverrClient
AsyncClient = AsyncFiverrClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Fiverr'
PLATFORM = 'fiverr'
CONTRACT_REVISION = 'sha256:caa6915dc49100b090f504d4dc3af727a23a080246075b1604fc9d7262f4911b'

__all__ = [
    "FiverrClient", "AsyncFiverrClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
