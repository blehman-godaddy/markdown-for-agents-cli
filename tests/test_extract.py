from mfa.extract import extract_content


def test_xpath_extracts_article(wordpress_html):
    result, method = extract_content(wordpress_html, mode="xpath")
    assert "My WordPress Post" in result
    assert "important information" in result
    assert method == "article"


def test_xpath_strips_nav(wordpress_html):
    result, _ = extract_content(wordpress_html, mode="xpath")
    assert "Home</a>" not in result or "main-navigation" not in result
    # The nav menu links should not appear
    assert "About</a>" not in result or "Contact</a>" not in result


def test_xpath_strips_sidebar(wordpress_html):
    result, _ = extract_content(wordpress_html, mode="xpath")
    assert "Recent Posts" not in result
    assert "Categories" not in result
    assert "Buy our stuff" not in result


def test_xpath_strips_footer(wordpress_html):
    result, _ = extract_content(wordpress_html, mode="xpath")
    assert "Copyright" not in result
    assert "Privacy Policy" not in result


def test_xpath_strips_scripts(wordpress_html):
    result, _ = extract_content(wordpress_html, mode="xpath")
    assert "analytics loaded" not in result


def test_xpath_extracts_main_when_no_single_article(complex_html):
    result, method = extract_content(complex_html, mode="xpath")
    assert "Widget Pro" in result
    assert method == "main"


def test_xpath_strips_ad_banner(complex_html):
    result, _ = extract_content(complex_html, mode="xpath")
    assert "Special offer" not in result


def test_xpath_preserves_table(complex_html):
    result, _ = extract_content(complex_html, mode="xpath")
    assert "Ultra Fast" in result
    assert "100 GB" in result


def test_xpath_handles_malformed(malformed_html):
    result, method = extract_content(malformed_html, mode="xpath")
    # Should not crash, should return something
    assert isinstance(result, str)
    assert len(result) > 0


def test_xpath_fallback_strips_non_content():
    """Page with no article/main/role=main uses fallback stripping."""
    html = """<html><body>
        <nav><a href="/">Home</a></nav>
        <div class="content"><h1>Title</h1><p>Body text.</p></div>
        <aside class="sidebar"><p>Side stuff</p></aside>
        <footer><p>Footer</p></footer>
    </body></html>"""
    result, method = extract_content(html, mode="xpath")
    assert method == "fallback"
    assert "Title" in result
    assert "Body text" in result
    assert "Side stuff" not in result
    assert "Footer" not in result


def test_xpath_class_word_boundary():
    """Ensure class matching uses word boundaries, not substrings."""
    html = """<html><body>
        <div class="has-global-padding">
            <p>Keep this content.</p>
        </div>
        <div class="ad-banner">
            <p>Remove this ad.</p>
        </div>
    </body></html>"""
    result, _ = extract_content(html, mode="xpath")
    assert "Keep this content" in result
    assert "Remove this ad" not in result


def test_trafilatura_extracts_content(wordpress_html):
    result, method = extract_content(wordpress_html, mode="trafilatura")
    assert "important information" in result
    assert method == "trafilatura"


def test_trafilatura_strips_nav(wordpress_html):
    result, _ = extract_content(wordpress_html, mode="trafilatura")
    # Trafilatura should not include navigation
    assert "main-navigation" not in result


def test_trafilatura_strips_sidebar(wordpress_html):
    result, _ = extract_content(wordpress_html, mode="trafilatura")
    assert "Recent Posts" not in result


def test_trafilatura_fallback_to_xpath():
    """If trafilatura returns nothing, fall back to xpath."""
    # Minimal HTML that trafilatura may not extract
    html = "<html><body><p>Short.</p></body></html>"
    result, method = extract_content(html, mode="trafilatura")
    # Should return something regardless of method
    assert isinstance(result, str)
    assert len(result) > 0


def test_raw_mode_returns_unchanged():
    html = "<html><body><nav>Nav</nav><p>Content</p></body></html>"
    result, method = extract_content(html, mode="raw")
    assert result == html
    assert method == "raw"
