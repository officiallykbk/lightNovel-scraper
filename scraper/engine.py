"""Core scraper engine logic extracted from main.py."""

from __future__ import annotations

import html
import logging
import re
import time
from pathlib import Path
from typing import Optional

import requests
from bs4 import BeautifulSoup
from readability import Document

from .config import ScraperConfig, ScraperJob

try:
    from ebooklib import epub
except ImportError:  # pragma: no cover
    epub = None

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,"
    "image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}


def build_url(base_url: str, story_code: int, chapter_num: int) -> str:
    """Build the full chapter URL from the base pattern."""
    base = base_url.rstrip("/")
    return f"{base}/{story_code}-{chapter_num}"


def fetch_with_requests(session: requests.Session, url: str) -> Optional[str]:
    """Fetch HTML using requests with headers and timeout."""
    try:
        response = session.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            logging.warning("HTTP %s on %s", response.status_code, url)
            return None
        return response.text
    except requests.RequestException as exc:
        logging.error("Requests failed for %s: %s", url, exc)
        return None


class PlaywrightFetcher:
    """Reuse a single Playwright browser instance across multiple chapters."""

    def __init__(self) -> None:
        self._playwright = None
        self._browser = None

    def _start_browser(self) -> bool:
        if self._browser is not None:
            return True

        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            logging.error(
                "Playwright is not installed. Run 'playwright install chromium'."
            )
            return False

        try:
            self._playwright = sync_playwright().start()
            self._browser = self._playwright.chromium.launch(headless=True)
            return True
        except Exception as exc:
            logging.error("Playwright browser startup failed: %s", exc)
            self.close()
            return False

    def fetch(self, url: str) -> Optional[str]:
        if not self._start_browser():
            return None

        try:
            page = self._browser.new_page(extra_http_headers=HEADERS)
            page.goto(url, timeout=30000)
            page.wait_for_selector("p", timeout=15000)
            html = page.content()
            page.close()
            return html
        except Exception as exc:
            logging.error("Playwright failed for %s: %s", url, exc)
            return None

    def close(self) -> None:
        try:
            if self._browser is not None:
                self._browser.close()
        except Exception as exc:
            logging.debug("Error closing Playwright browser: %s", exc)
        finally:
            self._browser = None

        try:
            if self._playwright is not None:
                self._playwright.stop()
        except Exception as exc:
            logging.debug("Error stopping Playwright: %s", exc)
        finally:
            self._playwright = None


def fetch_with_playwright(
    fetcher: PlaywrightFetcher, url: str
) -> Optional[str]:
    """Fallback fetcher using Playwright to render JavaScript pages."""
    return fetcher.fetch(url)


def fetch_html(
    session: requests.Session,
    url: str,
    min_html_len: int,
    playwright_fetcher: PlaywrightFetcher,
) -> Optional[str]:
    """Try requests first and fallback to Playwright if needed."""
    logging.info("Fetching: %s", url)
    html = fetch_with_requests(session, url)
    if html and len(html) >= min_html_len:
        return html

    logging.info("Short or missing HTML; using Playwright fallback.")
    return fetch_with_playwright(playwright_fetcher, url)


def remove_ad_elements(soup: BeautifulSoup) -> None:
    """Remove obvious ad or promo elements that Readability may leave behind."""
    ad_pattern = re.compile(
        r"\b(?:ad|ads|advert|banner|promo|sponsor|sidebar|popup|ins)\b"
    )

    for tag in soup.find_all(True):
        classes = " ".join(tag.get("class", []))
        tag_id = tag.get("id", "")
        combined = f"{classes} {tag_id}".lower()
        if ad_pattern.search(combined):
            tag.decompose()


def extract_text(html: str) -> Optional[tuple[str, str]]:
    """Extract the story body text from HTML using Readability + BeautifulSoup."""
    try:
        doc = Document(html)
        summary = doc.summary()
        soup = BeautifulSoup(summary, "html.parser")
        remove_ad_elements(soup)

        paragraphs = [
            p.get_text(strip=True) for p in soup.find_all("p") if p.get_text(strip=True)
        ]

        if not paragraphs:
            logging.warning("No paragraphs found after extraction.")
            return None

        text = "\n\n".join(paragraphs)
        title = doc.title() or "Chapter"
        return title, text
    except Exception as exc:
        logging.error("Extraction failed: %s", exc)
        return None


def write_text_output(output_path: Path, chapters: list[tuple[int, str, str]]) -> None:
    """Write chapters to a text file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        "".join(
            f"--- CHAPTER {chapter_num} ---\n\n{text}\n\n"
            for chapter_num, _title, text in chapters
        ),
        encoding="utf-8",
    )
    logging.info("Done. %s chapter(s) written to %s", len(chapters), output_path)


def write_epub_output(
    output_path: Path,
    chapters: list[tuple[int, str, str]],
    book_title: str,
) -> bool:
    """Write chapters to an EPUB file."""
    if epub is None:
        logging.error(
            "EPUB output requires ebooklib. Install it with 'pip install ebooklib'."
        )
        return False

    book = epub.EpubBook()
    book.set_identifier(f"py-extractor-{book_title}")
    book.set_title(book_title)
    book.set_language("en")
    book.add_author("py-extractor")

    epub_chapters = []
    for chapter_num, chapter_title, text in chapters:
        title = chapter_title or f"Chapter {chapter_num}"
        chapter_file = f"chapter_{chapter_num}.xhtml"
        html_body = "".join(
            f"<p>{html.escape(paragraph)}</p>"
            for paragraph in text.split("\n\n")
        )
        chapter_html = epub.EpubHtml(
            title=title,
            file_name=chapter_file,
            lang="en",
        )
        chapter_html.content = f"<h1>{html.escape(title)}</h1>{html_body}"
        book.add_item(chapter_html)
        epub_chapters.append(chapter_html)

    book.toc = tuple(epub_chapters)
    book.spine = ["nav", *epub_chapters]
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    output_path.parent.mkdir(parents=True, exist_ok=True)
    epub.write_epub(str(output_path), book)
    logging.info("Done. %s chapter(s) written to %s", len(chapters), output_path)
    return True


def compile_chapters(
    base_url: str,
    story_code: int,
    start: int,
    end: int,
    request_delay: float,
    min_html_len: int,
) -> list[tuple[int, str, str]]:
    """Fetch and extract all chapters in the requested range."""
    session = requests.Session()
    chapters: list[tuple[int, str, str]] = []
    skipped: list[int] = []
    playwright_fetcher = PlaywrightFetcher()

    logging.info("Starting scrape: chapters %s to %s", start, end)

    try:
        for chapter_num in range(start, end + 1):
            url = build_url(base_url, story_code, chapter_num)
            html = fetch_html(session, url, min_html_len, playwright_fetcher)
            if not html:
                logging.warning(
                    "Skipping chapter %s because fetch failed.", chapter_num
                )
                skipped.append(chapter_num)
                continue

            extraction = extract_text(html)
            if not extraction:
                logging.warning(
                    "Skipping chapter %s because extraction failed.", chapter_num
                )
                skipped.append(chapter_num)
                continue

            chapter_title, text = extraction
            chapters.append((chapter_num, chapter_title, text))
            logging.info("Chapter %s extracted (%s chars).", chapter_num, len(text))

            if chapter_num < end:
                time.sleep(request_delay)
    finally:
        playwright_fetcher.close()

    if skipped:
        logging.warning("Skipped chapters: %s", skipped)

    return chapters


def run_scrape(config: ScraperConfig) -> list[tuple[int, str, str]]:
    """Execute a scrape job with the given config."""
    return compile_chapters(
        base_url=config.base_url,
        story_code=config.story_code,
        start=config.start_chapter,
        end=config.end_chapter,
        request_delay=config.request_delay,
        min_html_len=config.min_html_len,
    )
