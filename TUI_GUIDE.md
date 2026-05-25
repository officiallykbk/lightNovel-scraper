# 📖 Novel Scraper TUI - Complete Guide

## Overview

The Terminal User Interface (TUI) for the Light Novel Scraper provides a modern, keyboard-friendly way to manage your scraping jobs. Built with **Textual**, it offers both a simple mode for casual users and an advanced mode for power users.

## Launch the TUI

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Launch TUI
python main.py --ui

# Or use the --tui alias
python main.py --tui
```

**Note:** The CLI is still available and unchanged:
```powershell
python main.py --start 1161 --end 1163 --format epub
```

---

## 🏠 Home Screen

When you launch the TUI, you'll see the home screen with two options:

```
📖 Light Novel Scraper
Choose your scraping mode below

  🚀 Quick Start (Simple)
  
  ⚙️ Advanced (Full Control)
```

**Navigation:**
- Press `↓` (Down Arrow) to move between buttons
- Press `Enter` to select
- Press `Q` to quit

---

## 🚀 Quick Start Mode (Simple)

Perfect for casual users who just want to scrape novels with sensible defaults.

### Features

- **Pre-filled defaults**: Base URL, story code, chapter range all ready to go
- **Format selector**: Toggle between TXT and EPUB with one click
- **Input validation**: Checks for invalid ranges, negative delays, empty fields
- **One-click scraping**: Enter → Scrape → Done

### Form Fields

| Field | Default | Type | Notes |
|-------|---------|------|-------|
| Base URL | `https://mvlempyr.io/chapter/` | Text | Full URL to novel site |
| Story Code | `5150` | Integer | Story ID on the platform |
| Start Chapter | `1161` | Integer | First chapter to scrape |
| End Chapter | `1163` | Integer | Last chapter to scrape |
| Request Delay | `2.5` | Number | Seconds between requests (prevents rate limiting) |
| Output Format | TXT/EPUB | Toggle | File format for output |

### Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Tab` / `Shift+Tab` | Navigate between fields |
| `Space` | Toggle format buttons |
| `Enter` | Activate button / Start scraping |
| `Esc` | Go back to home |

### Example Workflow

1. Modify any fields if needed (or keep defaults)
2. Toggle format: **TXT** for plain text, **EPUB** for e-book
3. Click **▶️ Start Scraping** or press Enter
4. Watch the progress and notifications
5. See success message with file location
6. Click **🔙 Back** to return home

---

## ⚙️ Advanced Mode (Full Control)

For power users who want granular control, job queuing, and live monitoring.

### Layout

**Left Panel:**
- **📋 Job Queue** - Table of all scraping jobs with status, progress, and ETA
- **Control Buttons** - Add, Pause, Resume, Cancel jobs

**Right Panel:**
- **📊 Logs & Status** - Real-time log viewer with color-coded messages
- **⚙️ Settings** - Fine-tune scraper parameters

### Job Queue Table

| Column | Description |
|--------|-------------|
| **Job ID** | Unique identifier (shortened) |
| **Title** | Chapters being scraped (e.g., "Chapters 1161-1163") |
| **Progress** | Percentage complete (0-100%) |
| **Status** | queued / running / paused / completed / failed |
| **Chapters** | X/Y (completed / total) |
| **ETA** | Estimated time remaining |

### Job Management

**Keyboard Shortcuts:**

| Key | Action |
|-----|--------|
| `N` | Open Add Job modal |
| `P` | Pause selected job |
| `R` | Resume selected job |
| `X` | Cancel selected job |
| `S` | Toggle settings panel |
| `C` | Clear logs |
| `↑` / `↓` | Select job from queue |
| `Esc` | Go back to home |

**Button Actions:**

- **➕ New** - Open modal to create a new scraping job
- **⏸ Pause** - Pause the selected job (stop momentarily)
- **▶ Resume** - Resume a paused job
- **✖ Cancel** - Cancel the selected job

### Add Job Modal

When you press `N` or click **➕ New**, a modal appears:

```
Add New Scraping Job

Base URL: [https://mvlempyr.io/chapter/]
Story Code: [5150]
Start Chapter: [1161]    End Chapter: [1163]

[✅ Add Job]  [❌ Cancel]
```

**Validations:**
- Start chapter must be ≤ end chapter
- All fields must be filled
- Story code and chapters must be integers

### Log Viewer

Real-time logs with color coding:

```
[INFO   ] Advanced mode initialized
[INFO   ] Press 'N' to create a new job
[INFO   ] Job queued: Chapters 1161-1163 (1161-1163)
[WARN   ] Job paused: Chapters 1161-1163
[ERROR  ] Failed to connect to host
```

**Log Levels:**
- `INFO` - Green - General information
- `WARN` - Yellow - Warnings (paused jobs, skipped chapters)
- `ERROR` - Red - Errors (network, parsing)
- `DEBUG` - Dim - Debug information

### Settings Panel

Configure global scraper behavior:

| Setting | Default | Range | Notes |
|---------|---------|-------|-------|
| Request Delay | 2.5s | 0+ | Seconds between chapter requests |
| Min HTML Length | 500 | 0+ | Threshold for Playwright fallback |
| Default Format | TXT | TXT/EPUB | Default output format |
| Max Concurrent | 1 | 1+ | Max simultaneous jobs (Phase 4+) |

**Buttons:**
- **💾 Save** - Save current settings
- **↺ Reset** - Restore default values

---

## 📊 Status & Progress Tracking

### Job States

```
queued    → waiting to run
   ↓
running   → actively scraping chapters
   ↓
paused    → temporarily stopped (can resume)
   ↓
completed → finished successfully ✅
```

or

```
running → failed → (can retry or cancel)
```

### Progress Indicators

- **Progress %** - Visual percentage of chapters completed (0-100%)
- **Chapters X/Y** - Current/total chapters
- **ETA MM:SS** - Estimated time remaining
- **Live logs** - Real-time feedback on what's happening

---

## ⌨️ Global Keyboard Shortcuts

| Key | Mode | Action |
|-----|------|--------|
| `Q` | Any | Quit application |
| `Esc` | Any | Go back / Close modal |
| `Tab` | Forms | Next field |
| `Shift+Tab` | Forms | Previous field |
| `?` | (Future) | Show help / keybindings |

---

## 📁 Output Files

### Default Locations

Files are saved in the current working directory:

```
Novel_scraper/
├── novel_chapters_1161_1163.txt    # Simple mode output
├── novel_chapters_1161_1163.epub   # EPUB format
└── (any custom path you specify)
```

### File Formats

**TXT Format:**
```
--- CHAPTER 1161 ---

Chapter content paragraph 1...

Chapter content paragraph 2...

--- CHAPTER 1162 ---

...
```

**EPUB Format:**
- Standard e-book format
- Readable on Kindle, Kobo, Apple Books, etc.
- Includes metadata, TOC, and formatting

---

## 🎨 UI Design Principles

The TUI follows modern design principles inspired by designmd.ai:

✓ **Clean hierarchy** - Clear labels, organized sections, proper spacing
✓ **Professional appearance** - Borders, colors, and typography designed for terminal
✓ **Keyboard-first** - All features accessible without mouse
✓ **Progressive disclosure** - Simple mode hides complexity, advanced shows power
✓ **Real-time feedback** - Notifications, logs, and status updates
✓ **Color-coded information** - Easy visual scanning (errors in red, success in green)

---

## 🔧 Configuration & Persistence

### Config File Location

Settings are stored in:
```
~/.novel-scraper/config.json
```

This allows settings to persist between sessions.

### Example Config

```json
{
  "request_delay": 2.5,
  "min_html_len": 500,
  "default_format": "epub",
  "concurrent_jobs": 1
}
```

---

## 🐛 Troubleshooting

### "Playwright is not installed"
```powershell
playwright install chromium
```

### "No chapters were extracted"
- Check if the URL is correct
- Try increasing `min_html_len` in settings
- Check network connection

### "Start chapter must be <= end chapter"
- Ensure start chapter number is smaller or equal to end chapter

### Jobs not executing (Phase 4 feature)
- Currently, jobs show state but don't auto-execute
- Phase 4 adds background job workers
- For now, use Simple mode to scrape

---

## 📝 File Structure

```
Novel_scraper/
├── main.py                 # CLI entry point + --ui flag
├── scraper/
│   ├── __init__.py
│   ├── config.py          # Job & config dataclasses
│   └── engine.py          # Core scraper logic
├── tui/
│   ├── __init__.py
│   ├── app.py             # Main app + screen routing
│   ├── screens/
│   │   ├── __init__.py
│   │   ├── home.py        # Mode selector
│   │   ├── simple.py      # Quick Start form
│   │   ├── advanced.py    # Job queue + logs + settings
│   │   └── results.py     # Results summary
│   └── widgets/
│       ├── __init__.py
│       ├── job_table.py   # Job queue table
│       ├── log_viewer.py  # Log display
│       └── settings_panel.py # Settings form
└── pyproject.toml         # Dependencies
```

---

## 🚀 Next Phases (Roadmap)

### Phase 4: Async Job Workers ⏳
- Background job execution
- Non-blocking UI during scraping
- Concurrent job support
- Real progress updates

### Phase 5: Styling & Polish
- Dark/Light mode toggle
- Theme customization
- Help modal (press `?`)
- Advanced error recovery

### Phase 6: Testing & Refinement
- Comprehensive unit tests
- Edge case handling
- Performance optimization

---

## 💡 Tips & Tricks

1. **Batch Scraping**: Use Advanced mode to queue multiple jobs with different chapter ranges
2. **Long Novels**: Set request delay to 3-5 seconds to be respectful to servers
3. **Format Choice**: Use EPUB for portable reading, TXT for simple text access
4. **Network Issues**: If scraping fails mid-way, pause the job and resume later
5. **Settings**: Adjust `min_html_len` if the site is JavaScript-heavy

---

## 📞 Support

For issues or feature requests:
1. Check the logs (Advanced mode) for error messages
2. Verify network connectivity
3. Ensure the target URL is still accessible
4. Try resetting settings to defaults

---

**Version:** 1.0 (Phases 1-3 Complete)  
**Last Updated:** May 25, 2026  
**Framework:** Textual 0.60+  
**Python:** 3.11+
