"""Extract clean text from web pages."""

import trafilatura


def fetch_web_content(url: str) -> str | None:
    """
    Download and extract the main text content from a URL.

    Returns clean article text, or None if extraction fails.
    """
    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        return None
    return trafilatura.extract(downloaded)
