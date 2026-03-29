"""HTML to Markdown conversion with post-processing."""

import re
from math import ceil

from markdownify import markdownify as md


def html_to_markdown(html: str, meta: bool = True, extraction_method: str = "raw") -> str:
    """Convert an HTML string to clean markdown.

    Args:
        html: HTML content to convert.
        meta: If True, append token metadata comment.
        extraction_method: Label for the mfa-meta extraction field.

    Returns:
        Markdown string.
    """
    if not html or not html.strip():
        return ""

    html_len = len(html)

    markdown = md(
        html,
        heading_style="ATX",
        strip=["img"],
        autolinks=True,
        escape_asterisks=False,
        escape_underscores=False,
    )

    # Clean backslash-escaped quotes
    markdown = markdown.replace('\\"', '"').replace("\\'", "'")

    # Remove spurious quotes around URLs in links: [text]("url") -> [text](url)
    markdown = re.sub(r'\("([^"]*?)"\)', r"(\1)", markdown)

    # Remove spurious quotes in image alt: !["alt"](url) -> ![alt](url)
    markdown = re.sub(r'!\["([^"]*?)"\]', r"![\1]", markdown)

    # Collapse 3+ blank lines to 2
    markdown = re.sub(r"\n{3,}", "\n\n", markdown)

    # Trim trailing whitespace
    markdown = markdown.rstrip() + "\n"

    if meta:
        token_estimate = ceil(len(markdown) / 4)
        html_token_estimate = ceil(html_len / 4)
        reduction = (
            round((1 - token_estimate / html_token_estimate) * 100)
            if html_token_estimate > 0
            else 0
        )
        markdown += (
            f"\n<!-- mfa-meta:tokens={token_estimate}"
            f" html-tokens={html_token_estimate}"
            f" reduction={reduction}%"
            f" extraction={extraction_method} -->\n"
        )

    return markdown
