"""Results screen showing scrape completion."""

from textual.app import ComposeResult
from textual.containers import Container, Vertical
from textual.screen import Screen
from textual.widgets import Button, Label, Static


class ResultsScreen(Screen):
    """Screen showing scrape results and summary."""

    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    def __init__(self, success: bool, message: str, details: dict | None = None, **kwargs):
        super().__init__(**kwargs)
        self.success = success
        self.message = message
        self.details = details or {}

    def compose(self) -> ComposeResult:
        """Create child widgets for the results screen."""
        with Container():
            with Vertical():
                if self.success:
                    yield Label("[bold green]✅ Scraping Complete![/bold green]")
                else:
                    yield Label("[bold red]❌ Scraping Failed[/bold red]")

                yield Static("")
                yield Label(self.message)
                yield Static("")

                # Show details if available
                if self.details:
                    for key, value in self.details.items():
                        yield Label(f"[dim]{key}:[/dim] {value}")
                    yield Static("")

                # Action buttons
                yield Button("🔙 Return to Home", id="home_btn", variant="primary")
                yield Button("📋 Try Again", id="retry_btn", variant="default")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "home_btn":
            self.app.pop_screen()
            if self.app.screen_stack:
                self.app.pop_screen()  # Pop current screen to get back to home
        elif event.button.id == "retry_btn":
            self.app.pop_screen()

    def action_back(self) -> None:
        """Go back."""
        self.app.pop_screen()
