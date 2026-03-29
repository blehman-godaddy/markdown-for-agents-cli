from mfa import html_to_markdown


def test_html_to_markdown_basic():
    html = "<h1>Hello</h1><p>World</p>"
    md = html_to_markdown(html)
    assert "# Hello" in md
    assert "World" in md
    assert "<!-- mfa-meta:" in md


def test_html_to_markdown_xpath_mode(wordpress_html):
    md = html_to_markdown(wordpress_html, xpath=True)
    assert "important information" in md
    assert "Recent Posts" not in md


def test_html_to_markdown_raw_mode():
    html = "<nav>Nav</nav><p>Content</p>"
    md = html_to_markdown(html, raw=True)
    # Raw mode should not strip nav
    assert "Nav" in md
    assert "Content" in md


def test_html_to_markdown_no_meta():
    html = "<p>Hello</p>"
    md = html_to_markdown(html, meta=False)
    assert "<!-- mfa-meta:" not in md


def test_html_to_markdown_wordpress_default(wordpress_html):
    md = html_to_markdown(wordpress_html)
    # Default trafilatura mode should extract content
    assert "important information" in md
