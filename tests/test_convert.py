from mfa.convert import html_to_markdown


def test_basic_heading_and_paragraph():
    html = "<h1>Title</h1><p>Hello <strong>bold</strong> and <em>italic</em>.</p>"
    md = html_to_markdown(html)
    assert "# Title" in md
    assert "**bold**" in md
    assert "*italic*" in md


def test_links_preserved():
    html = '<p>Visit <a href="https://example.com">Example</a>.</p>'
    md = html_to_markdown(html)
    assert "[Example](https://example.com)" in md


def test_unordered_list():
    html = "<ul><li>One</li><li>Two</li><li>Three</li></ul>"
    md = html_to_markdown(html)
    assert "* One" in md or "- One" in md
    assert "* Two" in md or "- Two" in md


def test_ordered_list():
    html = "<ol><li>First</li><li>Second</li></ol>"
    md = html_to_markdown(html)
    assert "1. First" in md
    assert "2. Second" in md


def test_table_conversion():
    html = """<table>
        <thead><tr><th>Name</th><th>Value</th></tr></thead>
        <tbody><tr><td>A</td><td>1</td></tr></tbody>
    </table>"""
    md = html_to_markdown(html)
    assert "Name" in md
    assert "Value" in md
    assert "|" in md


def test_blockquote():
    html = "<blockquote><p>A wise quote.</p></blockquote>"
    md = html_to_markdown(html)
    assert "> A wise quote." in md


def test_code_block():
    html = "<pre><code>print('hello')</code></pre>"
    md = html_to_markdown(html)
    assert "print('hello')" in md


def test_strikethrough():
    html = "<p>This is <del>wrong</del> right.</p>"
    md = html_to_markdown(html)
    assert "~~wrong~~" in md


def test_excessive_blank_lines_collapsed():
    html = "<p>First</p><br><br><br><br><p>Second</p>"
    md = html_to_markdown(html)
    assert "\n\n\n" not in md


def test_meta_comment_appended():
    html = "<p>Some content here.</p>"
    md = html_to_markdown(html, meta=True)
    assert "<!-- mfa-meta:" in md
    assert "tokens=" in md
    assert "reduction=" in md


def test_meta_comment_omitted():
    html = "<p>Some content here.</p>"
    md = html_to_markdown(html, meta=False)
    assert "<!-- mfa-meta:" not in md


def test_spurious_quotes_in_links_cleaned():
    html = '<p><a href="https://example.com">Link</a></p>'
    md = html_to_markdown(html)
    # Should not have ("url") pattern
    assert '("' not in md


def test_simple_fixture(simple_html):
    md = html_to_markdown(simple_html)
    assert "# Hello World" in md
    assert "**bold**" in md
    assert "[link](https://example.com)" in md
    assert "Item one" in md
