import httpx
import pytest

from mfa.fetch import fetch_url


def test_fetch_returns_html(httpx_mock):
    httpx_mock.add_response(
        url="https://example.com",
        html="<html><body><p>Hello</p></body></html>",
    )
    result = fetch_url("https://example.com")
    assert "<p>Hello</p>" in result


def test_fetch_follows_redirects(httpx_mock):
    httpx_mock.add_response(
        url="https://example.com",
        status_code=301,
        headers={"Location": "https://example.com/page"},
    )
    httpx_mock.add_response(
        url="https://example.com/page",
        html="<html><body><p>Redirected</p></body></html>",
    )
    result = fetch_url("https://example.com")
    assert "Redirected" in result


def test_fetch_raises_on_404(httpx_mock):
    httpx_mock.add_response(
        url="https://example.com/missing",
        status_code=404,
    )
    with pytest.raises(httpx.HTTPStatusError):
        fetch_url("https://example.com/missing")


def test_fetch_raises_on_500(httpx_mock):
    httpx_mock.add_response(
        url="https://example.com/error",
        status_code=500,
    )
    with pytest.raises(httpx.HTTPStatusError):
        fetch_url("https://example.com/error")


def test_fetch_respects_timeout(httpx_mock):
    httpx_mock.add_response(url="https://example.com", html="<p>OK</p>")
    # Should not raise with valid timeout
    result = fetch_url("https://example.com", timeout=5.0)
    assert "OK" in result
