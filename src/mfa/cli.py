"""CLI entry point for mfa."""

from __future__ import annotations

import argparse
import sys

from mfa.__version__ import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mfa",
        description="Fetch web pages and convert HTML to markdown.",
    )
    parser.add_argument(
        "url",
        nargs="?",
        default=None,
        help="URL to fetch. If omitted, reads HTML from stdin.",
    )
    parser.add_argument(
        "--xpath",
        action="store_true",
        help="Use XPath extraction (server-compatible) instead of trafilatura.",
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="Skip content extraction, convert full HTML.",
    )
    parser.add_argument(
        "--no-meta",
        action="store_true",
        help="Omit token metadata comment from output.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Fetch timeout in seconds (default: 10).",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"mfa {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    meta = not args.no_meta

    if args.url:
        from mfa import fetch_and_convert

        try:
            result = fetch_and_convert(
                args.url,
                xpath=args.xpath,
                raw=args.raw,
                meta=meta,
                timeout=args.timeout,
            )
        except Exception as e:
            print(f"mfa: error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        if sys.stdin.isatty():
            parser.print_help()
            sys.exit(0)

        from mfa import html_to_markdown

        html = sys.stdin.read()
        if not html.strip():
            sys.exit(0)

        result = html_to_markdown(html, xpath=args.xpath, raw=args.raw, meta=meta)

    sys.stdout.write(result)


if __name__ == "__main__":
    main()
