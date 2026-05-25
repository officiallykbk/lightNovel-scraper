"""Simple mode screen for quick scraping."""

import logging
from pathlib import Path

from textual.app import ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import Button, Input, Label, Static

from scraper.config import ScraperConfig
from scraper.engine import run_scrape, write_text_output, write_epub_output


class SimpleScreen(Screen):
    """Simple scraping form with sensible defaults."""

    BINDINGS = [
        ("escape", "back", "Back"),
        ("ctrl+c", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        """Create child widgets for the simple screen."""
        with Container():
            with Vertical():
                yield Label("[bold cyan]Quick Start - Simple Scraping[/]")
                yield Static("")

                # Base URL
                yield Label("Base URL:")
                yield Input(
                    value="https://mvlempyr.io/chapter/",
                    id="base_url",
                    type="text",
                )
                yield Static("")

                # Story Code
                yield Label("Story Code:")
                yield Input(value="5150", id="story_code", type="integer")
                yield Static("")

                # Chapter Range
                yield Horizontal(
                    Vertical(
                        Label("Start Chapter:"),
                        Input(value="1161", id="start_chapter", type="integer"),
                    ),
                    Vertical(
                        Label("End Chapter:"),
                        Input(value="1163", id="end_chapter", type="integer"),
                    ),
                )
                yield Static("")

                # Request Delay
                yield Label("Request Delay (seconds):")
                yield Input(value="2.5", id="request_delay", type="number")
                yield Static("")

                # Format Selection
                yield Label("Output Format:")
                yield Horizontal(
                    Button("TXT", id="format_txt", variant="primary"),
                    Button("EPUB", id="format_epub", variant="default"),
                    id="format_buttons",
                )
                yield Static("")

                # Action Buttons
                with Horizontal(id="action_buttons"):
                    yield Button("▶️ Start Scraping", id="scrape_btn", variant="primary")
                    yield Button("🔙 Back", id="back_btn", variant="default")

        self.selected_format = "txt"
        self.is_scraping = False

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "format_txt":
            self.selected_format = "txt"
            self.query_one("#format_txt", Button).variant = "primary"
            self.query_one("#format_epub", Button).variant = "default"

        elif event.button.id == "format_epub":
            self.selected_format = "epub"
            self.query_one("#format_txt", Button).variant = "default"
            self.query_one("#format_epub", Button).variant = "primary"

        elif event.button.id == "scrape_btn":
            self.action_scrape()

        elif event.button.id == "back_btn":
            self.app.pop_screen()

    def action_back(self) -> None:
        """Go back to home screen."""
        self.app.pop_screen()

    def action_scrape(self) -> None:
        """Validate inputs and start scraping."""
        if self.is_scraping:
            return

        try:
            # Validate and collect inputs
            base_url = self.query_one("#base_url", Input).value
            story_code = int(self.query_one("#story_code", Input).value)
            start_chapter = int(self.query_one("#start_chapter", Input).value)
            end_chapter = int(self.query_one("#end_chapter", Input).value)
            request_delay = float(self.query_one("#request_delay", Input).value)

            if not base_url:
                self.app.notify("❌ Base URL cannot be empty", severity="error")
                return

            if start_chapter > end_chapter:
                self.app.notify(
                    "❌ Start chapter must be <= end chapter", severity="error"
                )
                return

            if request_delay < 0:
                self.app.notify(
                    "❌ Request delay must be >= 0", severity="error"
                )
                return

            # Create config
            config = ScraperConfig(
                base_url=base_url,
                story_code=story_code,
                start_chapter=start_chapter,
                end_chapter=end_chapter,
                request_delay=request_delay,
                output_format=self.selected_format,
            )

            self.is_scraping = True
            self.query_one("#scrape_btn", Button).disabled = True

            # Show progress message
            self.app.notify(
                f"🔄 Starting scrape of {start_chapter}-{end_chapter}...",
                severity="information",
            )

            # Run scrape (blocking for now, will be async in Phase 4)
            chapters = run_scrape(config)

            if not chapters:
                self.app.notify("❌ No chapters were extracted", severity="error")
                self.is_scraping = False
                self.query_one("#scrape_btn", Button).disabled = False
                return

            # Write output
            output_path = config.get_output_path()
            if config.output_format == "txt":
                write_text_output(output_path, chapters)
            else:
                if not write_epub_output(
                    output_path, chapters, f"Chapters {start_chapter}-{end_chapter}"
                ):
                    self.app.notify("❌ Failed to write EPUB", severity="error")
                    self.is_scraping = False
                    self.query_one("#scrape_btn", Button).disabled = False
                    return

            # Success
            self.app.notify(
                f"✅ Scraping complete! Saved to {output_path}",
                severity="information",
            )
            self.is_scraping = False
            self.query_one("#scrape_btn", Button).disabled = False

        except ValueError as e:
            self.app.notify(f"❌ Invalid input: {e}", severity="error")
            self.is_scraping = False
            self.query_one("#scrape_btn", Button).disabled = False
        except Exception as e:
            self.app.notify(f"❌ Error: {e}", severity="error")
            logging.exception("Scraping error")
            self.is_scraping = False
            self.query_one("#scrape_btn", Button).disabled = False
