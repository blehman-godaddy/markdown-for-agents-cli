import subprocess
import sys
from pathlib import Path

FIXTURES_DIR = Path(__file__).parent / "fixtures"


def run_mfa(*args, stdin_data=None):
    """Run the mfa CLI and return (stdout, stderr, returncode)."""
    result = subprocess.run(
        [sys.executable, "-m", "mfa.cli", *args],
        input=stdin_data,
        capture_output=True,
        text=True,
    )
    return result.stdout, result.stderr, result.returncode


def test_cli_stdin_conversion():
    html = "<h1>Hello</h1><p>World</p>"
    stdout, stderr, code = run_mfa(stdin_data=html)
    assert code == 0
    assert "# Hello" in stdout
    assert "World" in stdout


def test_cli_stdin_with_xpath():
    html = (FIXTURES_DIR / "wordpress-post.html").read_text()
    stdout, stderr, code = run_mfa("--xpath", stdin_data=html)
    assert code == 0
    assert "important information" in stdout
    assert "Recent Posts" not in stdout


def test_cli_raw_mode():
    html = "<nav>Nav</nav><p>Content</p>"
    stdout, stderr, code = run_mfa("--raw", stdin_data=html)
    assert code == 0
    assert "Nav" in stdout


def test_cli_no_meta():
    html = "<p>Hello</p>"
    stdout, stderr, code = run_mfa("--no-meta", stdin_data=html)
    assert code == 0
    assert "<!-- mfa-meta:" not in stdout


def test_cli_version():
    stdout, stderr, code = run_mfa("--version")
    assert code == 0
    assert "0.1.0" in stdout
