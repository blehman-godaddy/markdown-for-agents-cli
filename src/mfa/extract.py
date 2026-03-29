"""Content extraction from HTML pages."""

from __future__ import annotations

from lxml import html as lxml_html
from lxml.html import tostring as html_tostring


def extract_content(raw_html: str, mode: str = "trafilatura") -> tuple[str, str]:
    """Extract main content from HTML.

    Args:
        raw_html: Full HTML page.
        mode: "trafilatura", "xpath", or "raw".

    Returns:
        Tuple of (extracted_html, extraction_method).
        extraction_method is one of: article, main, role-main, fallback, trafilatura, raw.
    """
    if mode == "raw":
        return raw_html, "raw"

    if mode == "xpath":
        return _extract_xpath(raw_html)

    return _extract_trafilatura(raw_html)


def _extract_trafilatura(raw_html: str) -> tuple[str, str]:
    """Use trafilatura for readability-style extraction."""
    import trafilatura

    result = trafilatura.extract(
        raw_html, output_format="html", include_links=True, include_tables=True
    )
    if result:
        return result, "trafilatura"

    # Fallback to xpath if trafilatura returns nothing
    return _extract_xpath(raw_html)


def _extract_xpath(raw_html: str) -> tuple[str, str]:
    """Port of the server-side PHP XPath extraction logic."""
    doc = lxml_html.fromstring(raw_html)

    # Priority: single <article> > <main> > [role="main"]
    content_node = None
    method = "fallback"

    articles = doc.cssselect("article")
    if len(articles) == 1:
        content_node = articles[0]
        method = "article"

    if content_node is None:
        mains = doc.cssselect("main")
        if mains:
            content_node = mains[0]
            method = "main"

    if content_node is None:
        role_mains = doc.xpath('//*[@role="main"]')
        if role_mains:
            content_node = role_mains[0]
            method = "role-main"

    if content_node is not None:
        # Strip script/style/noscript/iframe within content node
        for tag in ["script", "style", "noscript", "iframe"]:
            for el in content_node.cssselect(tag):
                el.getparent().remove(el)
        return _inner_html(content_node), method

    # Fallback: full-page stripping
    body = doc.cssselect("body")
    if body:
        root = body[0]
    else:
        root = doc

    # Strip non-content tags
    for tag in ["nav", "header", "footer", "aside", "script", "style", "noscript", "iframe"]:
        for el in root.cssselect(tag):
            if el.getparent() is not None:
                el.getparent().remove(el)

    # Strip by ARIA role
    for role in ["navigation", "banner", "contentinfo", "complementary"]:
        for el in root.xpath(f'.//*[@role="{role}"]'):
            if el.getparent() is not None:
                el.getparent().remove(el)

    # Strip by class keyword with word-boundary matching
    keywords = [
        "sidebar",
        "widget",
        "ad",
        "advertisement",
        "navigation",
        "menu",
        "breadcrumb",
    ]
    for kw in keywords:
        xpath_expr = (
            ".//*["
            f'contains(concat(" ", normalize-space(@class), " "), " {kw} ")'
            f' or contains(concat(" ", normalize-space(@class), " "), " {kw}-")'
            f' or contains(concat(" ", normalize-space(@class), "-"), "-{kw}-")'
            "]"
        )
        for el in root.xpath(xpath_expr):
            if el.getparent() is not None:
                el.getparent().remove(el)

    # Strip skip-links and scroll-to-top
    for el in root.xpath(
        './/*[contains(concat(" ", normalize-space(@class), " "), " skip-link ")'
        ' or contains(concat(" ", normalize-space(@class), " "), " screen-reader-text ")]'
    ):
        if el.getparent() is not None:
            el.getparent().remove(el)

    for el in root.xpath(
        './/*[contains(@class, "scroll-to-top") or contains(@class, "back-to-top")'
        ' or contains(@class, "scrolltop") or contains(@id, "scroll-top")'
        ' or contains(@id, "back-to-top")]'
    ):
        if el.getparent() is not None:
            el.getparent().remove(el)

    return _inner_html(root), "fallback"


def _inner_html(element) -> str:
    """Get the inner HTML of an lxml element."""
    parts = []
    if element.text:
        parts.append(element.text)
    for child in element:
        parts.append(html_tostring(child, encoding="unicode"))
    return "".join(parts)
