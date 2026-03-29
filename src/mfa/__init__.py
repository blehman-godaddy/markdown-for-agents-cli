"""markdown-for-agents-cli: Fetch web pages and convert HTML to markdown."""

from __future__ import annotations

from mfa.__version__ import __version__
from mfa.convert import html_to_markdown as _convert
from mfa.extract import extract_content
from mfa.fetch import fetch_url

__all__ = ["__version__", "html_to_markdown", "fetch_and_convert"]


def html_to_markdown(
    html: str,
    xpath: bool = False,
    raw: bool = False,
    meta: bool = True,
) -> str:
    """Convert an HTML string to markdown.

    Args:
        html: HTML content to convert.
        xpath: Use XPath extraction instead of trafilatura.
        raw: Skip content extraction entirely.
        meta: Append token metadata comment.
    """
    if raw:
        mode = "raw"
    elif xpath:
        mode = "xpath"
    else:
        mode = "trafilatura"

    extracted, method = extract_content(html, mode=mode)
    return _convert(extracted, meta=meta, extraction_method=method)


def fetch_and_convert(
    url: str,
    xpath: bool = False,
    raw: bool = False,
    meta: bool = True,
    timeout: float = 10.0,
) -> str:
    """Fetch a URL and convert the response to markdown.

    Args:
        url: URL to fetch.
        xpath: Use XPath extraction instead of trafilatura.
        raw: Skip content extraction entirely.
        meta: Append token metadata comment.
        timeout: Fetch timeout in seconds.
    """
    html = fetch_url(url, timeout=timeout)
    return html_to_markdown(html, xpath=xpath, raw=raw, meta=meta)
