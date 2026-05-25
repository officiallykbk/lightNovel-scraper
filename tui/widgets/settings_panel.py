"""Settings panel widget for configuring scraper options."""

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Label, Input, Static, Button
from textual.containers import Horizontal


class SettingsPanel(Static):
    """Panel for configuring scraper settings."""

    def compose(self) -> ComposeResult:
        """Create the settings panel layout."""
        with Vertical(id="settings_panel_container"):
            yield Label("[bold]⚙️ Scraper Settings[/bold]")
            yield Static("")

            # Request Delay
            yield Label("Request Delay (seconds):")
            yield Input(value="2.5", id="setting_delay", type="number")
            yield Static("")

            # Min HTML Length
            yield Label("Min HTML Length:")
            yield Input(value="500", id="setting_min_html", type="integer")
            yield Static("")

            # Output Format
            yield Label("Default Output Format:")
            with Horizontal():
                yield Button("TXT", id="setting_format_txt", variant="default")
                yield Button("EPUB", id="setting_format_epub", variant="primary")
            yield Static("")

            # Concurrent Jobs (Phase 4+)
            yield Label("Max Concurrent Jobs:")
            yield Input(value="1", id="setting_concurrent", type="integer")
            yield Static("")

            # Action Buttons
            with Horizontal(id="settings_actions"):
                yield Button("💾 Save", id="setting_save", variant="primary")
                yield Button("↺ Reset", id="setting_reset", variant="default")

    def get_settings(self) -> dict:
        """Get current settings as a dictionary."""
        return {
            "request_delay": float(self.query_one("#setting_delay", Input).value),
            "min_html_len": int(self.query_one("#setting_min_html", Input).value),
            "concurrent_jobs": int(self.query_one("#setting_concurrent", Input).value),
        }

    def reset_settings(self) -> None:
        """Reset settings to defaults."""
        self.query_one("#setting_delay", Input).value = "2.5"
        self.query_one("#setting_min_html", Input).value = "500"
        self.query_one("#setting_concurrent", Input).value = "1"
