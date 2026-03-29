# markdown-for-agents-cli

Fetch web pages and convert HTML to clean markdown for AI agents.

## Install

```bash
pipx install markdown-for-agents-cli
```

Or with pip:

```bash
pip install markdown-for-agents-cli
```

## CLI Usage

```bash
# Fetch a URL and convert to markdown
mfa https://example.com

# Pipe HTML from stdin
curl -s https://example.com | mfa

# Use server-compatible XPath extraction
mfa --xpath https://example.com

# Skip content extraction (convert full HTML)
mfa --raw https://example.com

# Omit token metadata comment
mfa --no-meta https://example.com
```

## Library Usage

```python
from mfa import html_to_markdown, fetch_and_convert

# Convert HTML string
md = html_to_markdown("<h1>Hello</h1><p>World</p>")

# Fetch URL and convert
md = fetch_and_convert("https://example.com")

# With XPath extraction mode
md = html_to_markdown(html, xpath=True)
```

## Content Extraction

By default, `mfa` uses [trafilatura](https://trafilatura.readthedocs.io/) for readability-style content extraction — it identifies the main content and strips navigation, sidebars, ads, and boilerplate.

Use `--xpath` for server-compatible extraction that matches the [markdown-for-agents](https://github.com/blehman/markdown-for-agents) Apache filter. This mode uses explicit XPath rules to find content containers (`<article>`, `<main>`, `[role="main"]`) and strip non-content elements by tag, class, and ARIA role.

Use `--raw` to skip extraction entirely and convert the full HTML.

## Claude Code Skill

Copy `skill/fetch-md.md` to `~/.claude/commands/` to add a `/fetch-md` slash command.

## Development

```bash
git clone https://github.com/blehman/markdown-for-agents-cli
cd markdown-for-agents-cli
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```
