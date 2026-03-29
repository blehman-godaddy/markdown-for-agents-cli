---
name: fetch-md
description: Fetch a URL and convert it to clean markdown
---

Fetch the provided URL and convert it to markdown using the `mfa` CLI.

## Usage

The user will provide a URL. Run `mfa` to fetch and convert it:

```bash
mfa <URL>
```

If the user asks for server-compatible extraction, add `--xpath`:

```bash
mfa --xpath <URL>
```

## Prerequisites

If `mfa` is not installed, tell the user:

> Install with: `pipx install markdown-for-agents-cli`

## Output

Present the markdown output directly in the conversation. If the output is very long (over 500 lines), summarize the key sections and offer to show specific parts.
