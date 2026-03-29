from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def simple_html():
    return (FIXTURES_DIR / "simple.html").read_text()


@pytest.fixture
def wordpress_html():
    return (FIXTURES_DIR / "wordpress-post.html").read_text()


@pytest.fixture
def complex_html():
    return (FIXTURES_DIR / "complex-layout.html").read_text()


@pytest.fixture
def malformed_html():
    return (FIXTURES_DIR / "malformed.html").read_text()
