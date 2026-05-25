"""Home screen with mode selector for the TUI application."""

from textual.app import ComposeResult
from textual.containers import Container, Vertical
from textual.screen import Screen
from textual.widgets import Button, Label, Static


class HomeScreen(Screen):
    """Home screen presenting Quick Start and Advanced modes."""

    BINDINGS = [("q", "quit", "Quit")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the home screen."""
        with Container():
            with Vertical():
                yield Static("", id="spacer_top")
                yield Label("📖 [bold cyan]Light Novel Scraper[/]", id="title")
                yield Static("", id="spacer_1")
                yield Label(
                    "[dim]Choose your scraping mode below[/]",
                    id="subtitle",
                )
                yield Static("", id="spacer_2")
                yield Button("🚀 Quick Start (Simple)", id="simple_mode")
                yield Static("", id="spacer_3")
                yield Button("⚙️ Advanced (Full Control)", id="advanced_mode")
                yield Static("", id="spacer_bottom")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "simple_mode":
            self.app.push_screen("simple")
        elif event.button.id == "advanced_mode":
            self.app.push_screen("advanced")

    def on_mount(self) -> None:
        """Apply styling when mounted."""
        # Center focus on the first button
        self.query_one("#simple_mode", Button).focus()
