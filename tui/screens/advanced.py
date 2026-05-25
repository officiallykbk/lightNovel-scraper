"""Advanced mode screen with job queue and full controls."""

import logging
from datetime import datetime

from textual.app import ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import Button, Label, Input, Static

from scraper.config import ScraperConfig, ScraperJob
from tui.widgets.job_table import JobQueueTable
from tui.widgets.log_viewer import LogViewer
from tui.widgets.settings_panel import SettingsPanel


class AddJobModal(Screen):
    """Modal for adding a new scraping job."""

    BINDINGS = [
        ("escape", "cancel", "Cancel"),
    ]

    def compose(self) -> ComposeResult:
        """Create the add job form."""
        with Container():
            with Vertical():
                yield Label("[bold cyan]Add New Scraping Job[/]")
                yield Static("")

                yield Label("Base URL:")
                yield Input(value="https://mvlempyr.io/chapter/", id="job_url", type="text")
                yield Static("")

                yield Label("Story Code:")
                yield Input(value="5150", id="job_story", type="integer")
                yield Static("")

                yield Horizontal(
                    Vertical(
                        Label("Start Chapter:"),
                        Input(value="1161", id="job_start", type="integer"),
                    ),
                    Vertical(
                        Label("End Chapter:"),
                        Input(value="1163", id="job_end", type="integer"),
                    ),
                )
                yield Static("")

                with Horizontal(id="job_modal_actions"):
                    yield Button("✅ Add Job", id="confirm_job", variant="primary")
                    yield Button("❌ Cancel", id="cancel_job", variant="default")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "confirm_job":
            try:
                url = self.query_one("#job_url", Input).value
                story_code = int(self.query_one("#job_story", Input).value)
                start = int(self.query_one("#job_start", Input).value)
                end = int(self.query_one("#job_end", Input).value)

                if start > end:
                    self.app.notify("❌ Start chapter must be <= end chapter", severity="error")
                    return

                # Store data in app for parent screen to retrieve
                self.app.job_data = {
                    "url": url,
                    "story_code": story_code,
                    "start": start,
                    "end": end,
                }
                self.app.pop_screen()
            except ValueError as e:
                self.app.notify(f"❌ Invalid input: {e}", severity="error")

        elif event.button.id == "cancel_job":
            self.app.pop_screen()

    def action_cancel(self) -> None:
        """Cancel and close modal."""
        self.app.pop_screen()


class AdvancedScreen(Screen):
    """Advanced mode with job queue, logs, and settings."""

    BINDINGS = [
        ("n", "new_job", "New Job"),
        ("p", "pause_job", "Pause"),
        ("r", "resume_job", "Resume"),
        ("x", "cancel_job", "Cancel"),
        ("s", "show_settings", "Settings"),
        ("c", "clear_logs", "Clear Logs"),
        ("escape", "back", "Back"),
        ("ctrl+c", "quit", "Quit"),
    ]

    CSS = """
    AdvancedScreen {
        layout: grid;
        grid-size: 2 2;
        grid-columns: 1fr 1fr;
        grid-rows: 1fr 1fr;
    }

    #job_panel {
        row-span: 2;
        border: solid $accent;
        padding: 0 1;
    }

    #right_panel {
        layout: vertical;
        border: solid $accent;
        padding: 0 1;
    }

    #log_panel {
        height: 1fr;
        border: solid $accent;
        padding: 0 1;
    }

    #settings_panel_container {
        width: 1fr;
    }

    #job_modal_actions {
        width: 1fr;
        height: auto;
    }

    JobQueueTable {
        height: 1fr;
    }
    
    #job_actions {
        width: 1fr;
        height: auto;
    }
    """

    def compose(self) -> ComposeResult:
        """Create child widgets for the advanced screen."""
        # Job Queue Panel (Left)
        with Vertical(id="job_panel"):
            yield Label("[bold cyan]📋 Job Queue[/bold cyan]")
            yield JobQueueTable(id="job_table", cursor_type="row")
            with Horizontal(id="job_actions"):
                yield Button("➕ New", id="new_job_btn", variant="primary")
                yield Button("⏸ Pause", id="pause_job_btn", variant="default")
                yield Button("▶ Resume", id="resume_job_btn", variant="default")
                yield Button("✖ Cancel", id="cancel_job_btn", variant="error")

        # Right Panel (Logs + Settings)
        with Vertical(id="right_panel"):
            yield Label("[bold cyan]📊 Logs & Status[/bold cyan]")
            yield LogViewer(id="log_viewer")
            yield Static("")
            yield Label("[bold cyan]⚙️ Settings[/bold cyan]")
            yield SettingsPanel(id="settings_panel")

    def on_mount(self) -> None:
        """Initialize when screen mounts."""
        self.job_table = self.query_one("#job_table", JobQueueTable)
        self.log_viewer = self.query_one("#log_viewer", LogViewer)
        self.settings_panel = self.query_one("#settings_panel", SettingsPanel)

        # Add some example logs
        self.log_viewer.add_log("Advanced mode initialized", "INFO")
        self.log_viewer.add_log("Press 'N' to create a new job or click ➕ New", "INFO")
        self.log_viewer.add_log("Select a job and use Pause/Resume/Cancel buttons", "INFO")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "new_job_btn":
            self.action_new_job()
        elif event.button.id == "pause_job_btn":
            self.action_pause_job()
        elif event.button.id == "resume_job_btn":
            self.action_resume_job()
        elif event.button.id == "cancel_job_btn":
            self.action_cancel_job()

    def action_new_job(self) -> None:
        """Open modal to create a new job."""
        self.app.job_data = None
        self.app.push_screen(AddJobModal())
        # After modal closes, check if job data was set
        self.check_job_creation()

    def check_job_creation(self) -> None:
        """Check if a job was created and add it to the queue."""
        if hasattr(self.app, 'job_data') and self.app.job_data:
            data = self.app.job_data
            config = ScraperConfig(
                base_url=data["url"],
                story_code=data["story_code"],
                start_chapter=data["start"],
                end_chapter=data["end"],
            )

            job_id = f"job_{datetime.now().timestamp()}"
            job = ScraperJob(job_id=job_id, config=config, status="queued")

            self.job_table.add_job(job)
            self.log_viewer.add_log(
                f"Job queued: {job.title} ({data['start']}-{data['end']})", "INFO"
            )
            self.app.notify(f"✅ Job added: {job.title}", severity="information")
            self.app.job_data = None

    def action_pause_job(self) -> None:
        """Pause the selected job."""
        job = self.job_table.get_selected_job()
        if not job:
            self.app.notify("❌ No job selected", severity="error")
            return
        if job.status == "running":
            job.status = "paused"
            self.job_table.update_job(job)
            self.log_viewer.add_log(f"Job paused: {job.title}", "WARN")
        else:
            self.app.notify("❌ Job is not running", severity="error")

    def action_resume_job(self) -> None:
        """Resume the selected job."""
        job = self.job_table.get_selected_job()
        if not job:
            self.app.notify("❌ No job selected", severity="error")
            return
        if job.status == "paused":
            job.status = "running"
            self.job_table.update_job(job)
            self.log_viewer.add_log(f"Job resumed: {job.title}", "INFO")
        else:
            self.app.notify("❌ Job is not paused", severity="error")

    def action_cancel_job(self) -> None:
        """Cancel the selected job."""
        job = self.job_table.get_selected_job()
        if not job:
            self.app.notify("❌ No job selected", severity="error")
            return
        if job.status in ["queued", "paused", "running"]:
            job.status = "failed"
            job.error_message = "Cancelled by user"
            self.job_table.update_job(job)
            self.log_viewer.add_log(f"Job cancelled: {job.title}", "WARN")
        else:
            self.app.notify("❌ Job cannot be cancelled", severity="error")

    def action_show_settings(self) -> None:
        """Toggle settings panel visibility."""
        panel = self.query_one("#settings_panel", SettingsPanel)
        panel.display = not panel.display

    def action_clear_logs(self) -> None:
        """Clear the log viewer."""
        self.log_viewer.clear_logs()
        self.log_viewer.add_log("Logs cleared", "INFO")

    def action_back(self) -> None:
        """Go back to home screen."""
        self.app.pop_screen()
