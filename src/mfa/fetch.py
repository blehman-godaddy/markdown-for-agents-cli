"""URL fetching with httpx."""

from __future__ import annotations

import httpx

from mfa.__version__ import __version__


def fetch_url(url: str, timeout: float = 10.0) -> str:
    """Fetch a URL and return the response body as a string.

    Args:
        url: The URL to fetch.
        timeout: Request timeout in seconds.

    Returns:
        Response body as string.

    Raises:
        httpx.HTTPStatusError: On 4xx/5xx responses.
    """
    with httpx.Client(
        timeout=timeout,
        follow_redirects=True,
        headers={"User-Agent": f"mfa/{__version__}"},
    ) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.text
