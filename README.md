# mfa — Markdown For Agents

A CLI and Python library that fetches web pages and converts them to clean, focused markdown. Built for AI agents that need to read the web.

**The problem:** Web pages are full of navigation, sidebars, ads, and boilerplate. When an AI agent fetches a page, most of the tokens are wasted on noise.

**The solution:** `mfa` extracts the main content and converts it to markdown, typically reducing token usage by 60-80%.

```
$ mfa https://example.com/blog/post
# How to Build a Widget

The best widget starts with **good materials**.

| Feature | Free | Pro  |
| ------- | ---- | ---- |
| Speed   | Fast | Ultra|
| Support | Email| 24/7 |

For more details, see the [full docs](https://example.com/docs).

<!-- mfa-meta:tokens=142 html-tokens=1847 reduction=92% extraction=xpath -->
```

## Install

```bash
pipx install markdown-for-agents-cli
```

Or with pip:

```bash
pip install markdown-for-agents-cli
```

Requires Python 3.10+.

## CLI

```bash
# Fetch a URL and convert to markdown
mfa https://example.com

# Pipe HTML from any source
curl -s https://example.com | mfa
cat page.html | mfa

# Extraction modes
mfa --xpath https://example.com     # XPath rules (deterministic, server-compatible)
mfa --raw https://example.com       # No extraction, convert full HTML

# Options
mfa --no-meta https://example.com   # Omit token metadata comment
mfa --timeout 30 https://example.com # Custom fetch timeout (default: 10s)
```

When no URL is given, `mfa` reads from stdin. If stdin is a terminal, it prints help.

## Python API

```python
from mfa import html_to_markdown, fetch_and_convert

# Convert an HTML string
md = html_to_markdown(html_string)

# Fetch a URL and convert
md = fetch_and_convert("https://example.com")

# Use XPath extraction (matches server-side behavior)
md = html_to_markdown(html_string, xpath=True)

# Skip extraction entirely
md = html_to_markdown(html_string, raw=True)

# Suppress token metadata
md = html_to_markdown(html_string, meta=False)
```

## Content Extraction

`mfa` has three extraction modes that control how it finds the "real" content on a page:

### Default: Trafilatura (readability-style)

Uses [trafilatura](https://trafilatura.readthedocs.io/) to automatically identify main content. Works well on most pages without any configuration. If trafilatura can't identify content, falls back to XPath extraction.

### `--xpath`: Deterministic XPath rules

Finds content using semantic HTML containers in priority order:

1. Single `<article>` element
2. `<main>` element
3. `[role="main"]` element
4. **Fallback:** strips non-content by tag (`nav`, `header`, `footer`, `aside`), ARIA role, and CSS class

Class-based stripping uses word-boundary matching to avoid false positives — `"ad"` matches `"ad-banner"` but not `"has-global-padding"`.

This mode produces identical output to the server-side [markdown-for-agents](https://github.com/blehman/markdown-for-agents) Apache filter.

### `--raw`: No extraction

Converts the full HTML to markdown without stripping anything. Useful when you know the input is already clean content.

## Token Metadata

By default, `mfa` appends a metadata comment to the output:

```
<!-- mfa-meta:tokens=142 html-tokens=1847 reduction=92% extraction=xpath -->
```

This tells you:
- **tokens:** estimated markdown token count (~4 chars/token)
- **html-tokens:** estimated original HTML token count
- **reduction:** percentage of tokens saved
- **extraction:** which extraction mode was used

Use `--no-meta` to suppress this.

## Companion: Server-Side Filter

This is the client-side companion to [markdown-for-agents](https://github.com/blehman/markdown-for-agents), an Apache output filter that does the same conversion server-side via `Accept: text/markdown` content negotiation. Use whichever fits your setup:

- **Server-side** (`markdown-for-agents`): Install once on your server, any client gets markdown by sending `Accept: text/markdown`
- **Client-side** (`mfa`): No server changes needed, agents fetch and convert locally

## Claude Code Skill

Copy `skill/fetch-md.md` to `~/.claude/commands/` to get a `/fetch-md` slash command in [Claude Code](https://docs.anthropic.com/en/docs/claude-code).

## Development

```bash
git clone https://github.com/blehman/markdown-for-agents-cli
cd markdown-for-agents-cli
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```

## License

MIT
