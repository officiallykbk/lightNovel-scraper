# 📖 light-novel-epub-scraper

A professional light novel scraper with both **CLI** and **Terminal UI** modes. Uses `requests` with `playwright` fallback for JavaScript-rendered pages, featuring EPUB output support and real-time job monitoring.

## ✨ Features

### Core Scraping
- ✅ Fetches chapter pages by URL pattern
- ✅ Uses Mozilla Readability to extract story content
- ✅ Cleans HTML with BeautifulSoup
- ✅ Falls back to Playwright for JS-rendered pages
- ✅ Saves to `.txt` or `.epub` formats
- ✅ Configurable request delays (respects servers)

### New: Terminal User Interface (TUI) 🎉
- 🚀 **Quick Start Mode** - Pre-filled form, one-click scraping
- ⚙️ **Advanced Mode** - Job queue, live logs, settings panel
- ⌨️ **Keyboard-First** - Full keyboard navigation, no mouse needed
- 📊 **Real-Time Monitoring** - Progress tracking, live logs, ETA estimates
- 🎨 **Professional Design** - Modern TUI inspired by designmd.ai principles

## 📦 Installation

```powershell
# Create virtual environment
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1

# Install project with dependencies
pip install -e .

# Install Playwright for JS rendering (optional, but recommended)
playwright install chromium
```

## 🚀 Usage

### Option 1: Terminal UI (Recommended)

```powershell
# Launch the modern TUI interface
python main.py --ui
```

**Features:**
- 🎯 Simple Mode: Pre-filled defaults, one-click scraping
- 📋 Advanced Mode: Job queue, live monitoring, settings
- 💾 Saves files automatically
- 📚 See [TUI_GUIDE.md](TUI_GUIDE.md) for complete guide

### Option 2: Command-Line Interface (Classic)

```powershell
# Basic usage (uses defaults)
python main.py

# With custom options
python main.py --start 1161 --end 1163 --format epub

# Full example with all options
python main.py \
  --base-url https://mvlempyr.io/chapter/ \
  --story-code 5150 \
  --start 1161 \
  --end 1163 \
  --output novel.epub \
  --format epub \
  --delay 3.0 \
  --verbose
```

## 📋 CLI Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--ui, --tui` | - | Launch Terminal UI mode |
| `--base-url` | `https://mvlempyr.io/chapter/` | Base URL pattern for chapters |
| `--story-code` | `5150` | Story ID on the platform |
| `--start` | `1161` | First chapter to scrape |
| `--end` | `1163` | Last chapter to scrape |
| `--output` | Auto-generated | Output file path |
| `--format` | `epub` | Output format: `txt` or `epub` |
| `--delay` | `2.5` | Seconds between requests |
| `--min-html-len` | `500` | Min HTML length before Playwright fallback |
| `--verbose` | - | Enable verbose logging |

## 📚 Documentation

| Document | Content |
|----------|---------|
| **[TUI_GUIDE.md](TUI_GUIDE.md)** | Complete TUI user guide with screenshots |
| **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** | Technical architecture & roadmap |

## 📂 Output Files

Files are saved in the current directory by default:

```
novel_chapters_1161_1163.txt    # Plain text format
novel_chapters_1161_1163.epub   # E-book format
```

### Formats

**TXT Format:**
- Simple, portable plain text
- Chapter separators for easy reading
- Compatible with all text editors

**EPUB Format:**
- Standard e-book format
- Works on Kindle, Kobo, Apple Books, etc.
- Includes metadata and table of contents

## ⌨️ Keyboard Shortcuts (TUI)

### Home Screen
| Key | Action |
|-----|--------|
| `↓` / `↑` | Navigate between modes |
| `Enter` | Select mode |
| `Q` | Quit |

### Simple Mode
| Key | Action |
|-----|--------|
| `Tab` | Next field |
| `Shift+Tab` | Previous field |
| `Space` | Toggle buttons |
| `Enter` | Start scraping |
| `Esc` | Back to home |

### Advanced Mode
| Key | Action |
|-----|--------|
| `N` | New job |
| `P` | Pause job |
| `R` | Resume job |
| `X` | Cancel job |
| `S` | Show settings |
| `C` | Clear logs |
| `↑` / `↓` | Select job |
| `Esc` | Back to home |

See [TUI_GUIDE.md](TUI_GUIDE.md) for full keyboard reference.

## 🏗️ Project Structure

```
Novel_scraper/
├── main.py                    # Entry point (CLI + TUI launcher)
├── README.md                  # This file
├── TUI_GUIDE.md              # Complete TUI documentation
├── IMPLEMENTATION_SUMMARY.md  # Technical details
├── pyproject.toml            # Dependencies & build config
├── scraper/                  # Core scraper module
│   ├── config.py            # Configuration dataclasses
│   └── engine.py            # Scraping logic (decoupled)
└── tui/                      # Terminal UI module
    ├── app.py               # Main TUI application
    ├── screens/             # Screen definitions
    │   ├── home.py         # Mode selector
    │   ├── simple.py       # Quick Start mode
    │   ├── advanced.py     # Advanced mode
    │   └── results.py      # Results summary
    └── widgets/            # Reusable UI components
        ├── job_table.py    # Job queue table
        ├── log_viewer.py   # Log display
        └── settings_panel.py # Settings form
```

## ⚙️ Configuration

### TUI Settings (Advanced Mode)

In Advanced mode, adjust:
- **Request Delay** - Seconds between chapter requests (default: 2.5s)
- **Min HTML Length** - Threshold for Playwright fallback (default: 500)
- **Output Format** - TXT or EPUB (default: TXT)

Settings are live and can be saved for next session.

### CLI Defaults (Code)

Edit defaults in `main.py`:
```python
DEFAULT_BASE_URL = "https://mvlempyr.io/chapter/"
DEFAULT_STORY_CODE = 5150
DEFAULT_START_CHAPTER = 1161
DEFAULT_END_CHAPTER = 1163
DEFAULT_REQUEST_DELAY = 2.5
```

## 🔧 Troubleshooting

### Playwright not installed
```powershell
playwright install chromium
```

### "No chapters were extracted"
- Verify the URL is accessible
- Try increasing `--min-html-len`
- Check network connection
- Enable `--verbose` for debug logs

### Rate limiting / Blocked by server
- Increase `--delay` to 5+ seconds
- Add user-agent header (automatic)
- Try scraping at different times

### EPUB Creation Failed
- Ensure `ebooklib` is installed
- Check disk space
- Verify output path is valid

See [TUI_GUIDE.md](TUI_GUIDE.md#troubleshooting) for more help.

## 📊 Performance

| Task | Time |
|------|------|
| First launch | <2 seconds |
| Load 3 chapters | ~10 seconds (with 2.5s delay) |
| Generate EPUB | <1 second |

Memory usage: ~30-50MB during operation

## 🛣️ Roadmap

| Phase | Status | Features |
|-------|--------|----------|
| 1 | ✅ Complete | Foundation, backend refactor |
| 2 | ✅ Complete | Simple Mode UI |
| 3 | ✅ Complete | Advanced Mode, job queue, logs |
| 4 | 🔄 Planned | Async job workers, concurrent execution |
| 5 | 🔄 Planned | Polish, theming, persistence |
| 6 | 🔄 Planned | Testing, optimization |

## 💡 Tips

- **Quick Start**: Use Simple mode for one-off scrapes with defaults
- **Batch Jobs**: Use Advanced mode to queue multiple scraping jobs
- **Large Novels**: Set delay to 3-5 seconds to be respectful to servers
- **EPUB Format**: Better for reading on e-readers; TXT for plain text access
- **Verbose Mode**: Add `--verbose` to CLI for debug output

## 📝 Notes

- The project maintains backward compatibility with the original CLI
- Both TUI and CLI use the same underlying scraper engine
- Settings in Advanced mode apply only to that session (persistence planned)
- No scraping data is stored; only output files are created
- Respects server rate limits with configurable delays

## 🤝 Contributing

To extend the project:

1. **Add a widget** - Create in `tui/widgets/`
2. **Add a screen** - Create in `tui/screens/`
3. **Modify scraper** - Edit `scraper/engine.py`
4. **Update CLI** - Add args to `main.py`

## 📄 License

See project root for license information.

---

**Latest Version:** 1.0 (Phases 1-3)  
**Last Updated:** May 25, 2026  
**Framework:** Textual 0.60+  
**Python:** 3.11+  

**Quick Links:**
- [📖 Full TUI Guide](TUI_GUIDE.md)
- [🏗️ Technical Implementation](IMPLEMENTATION_SUMMARY.md)
- [🚀 Quick Start](#-usage)
