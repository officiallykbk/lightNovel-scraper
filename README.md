# light-novel-epub-scraper

A light novel scraper that uses `requests` first and falls back to `playwright` for JavaScript-rendered pages, with EPUB output support.

## Features

- Fetches chapter pages by URL pattern
- Uses Mozilla Readability to extract the story body
- Cleans HTML with BeautifulSoup
- Falls back to Playwright when the page appears to be JS-rendered or the response is too short
- Saves output to a single `.txt` file with chapter separators

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
playwright install chromium
```

## Usage

```powershell
python main.py --start 1161 --end 1163
```

Optional arguments:

```powershell
python main.py --base-url https://mvlempyr.io/chapter/ --story-code 5150 --start 1161 --end 1163 --output output.epub --format epub
```

## EPUB output

- Use `--format epub` to produce an EPUB file.
- The default output path is `novel_chapters_{start}_{end}.epub`.

## Notes

- If you use Playwright fallback, install Chromium with `playwright install chromium`.
- The default output file is `novel_chapters_START_END.txt`.
- Increase `--delay` if the site begins rate limiting or blocking requests.
