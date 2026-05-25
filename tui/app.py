"""Main Textual application for the novel scraper TUI."""

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer

from tui.screens.home import HomeScreen
from tui.screens.simple import SimpleScreen
from tui.screens.advanced import AdvancedScreen
from tui.screens.results import ResultsScreen


CSS = """
Screen {
    background: $surface;
    color: $text;
}

Label {
    margin-bottom: 1;
}

Input {
    width: 1fr;
    margin-bottom: 1;
}

Button {
    margin-right: 1;
}

Container {
    width: 1fr;
    height: 1fr;
    border: thick $accent;
    padding: 1;
}

Horizontal {
    width: 1fr;
    height: auto;
}

Vertical {
    width: 1fr;
    height: auto;
}

#title {
    dock: top;
    height: 3;
    content-align: center middle;
    text-style: bold;
}

#subtitle {
    dock: top;
    height: 1;
    content-align: center middle;
}

#spacer_top {
    height: 2;
}

#spacer_1 {
    height: 1;
}

#spacer_2 {
    height: 2;
}

#spacer_3 {
    height: 2;
}

#spacer_bottom {
    height: 3;
}

#action_buttons {
    dock: bottom;
    height: auto;
    margin-top: 1;
}

#format_buttons {
    height: auto;
    margin-bottom: 1;
}

#job_actions {
    height: auto;
    margin-top: 1;
}

#job_modal_actions {
    width: 1fr;
    height: auto;
}

#settings_actions {
    width: 1fr;
    height: auto;
}

#advanced_actions {
    width: 1fr;
    height: auto;
    dock: bottom;
}
"""


class NovelScraperApp(App):
    """Main TUI application for the novel scraper."""

    TITLE = "📖 Light Novel Scraper"
    SUBTITLE = "Scrape web novels with ease"
    CSS = CSS
    BINDINGS = [
        ("q", "quit", "Quit"),
    ]

    def on_mount(self) -> None:
        """Install screens and push the home screen."""
        self.install_screen(HomeScreen(), "home")
        self.install_screen(SimpleScreen(), "simple")
        self.install_screen(AdvancedScreen(), "advanced")
        self.push_screen("home")


def run_tui() -> None:
    """Run the TUI application."""
    app = NovelScraperApp()
    app.run()


if __name__ == "__main__":
    run_tui()
