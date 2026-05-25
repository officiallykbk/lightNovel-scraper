"""Log viewer widget for displaying real-time logs."""

from collections import deque
from textual.widgets import Static
from textual.reactive import reactive


class LogViewer(Static):
    """Display real-time log messages from scraping jobs."""

    MAX_LINES = 100
    logs: reactive[list[str]] = reactive([])

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.log_buffer: deque[str] = deque(maxlen=self.MAX_LINES)

    def add_log(self, message: str, level: str = "INFO") -> None:
        """Add a log message to the viewer."""
        formatted = f"[{level:8}] {message}"
        self.log_buffer.append(formatted)
        self.logs = list(self.log_buffer)
        self.update(self._render_logs())

    def clear_logs(self) -> None:
        """Clear all logs."""
        self.log_buffer.clear()
        self.logs = []
        self.update("")

    def _render_logs(self) -> str:
        """Render logs with color coding."""
        lines = []
        for log in self.logs:
            if "[ERROR" in log:
                lines.append(f"[red]{log}[/red]")
            elif "[WARN" in log:
                lines.append(f"[yellow]{log}[/yellow]")
            elif "[DEBUG" in log:
                lines.append(f"[dim]{log}[/dim]")
            else:
                lines.append(f"[green]{log}[/green]")
        return "\n".join(lines) if lines else "[dim]No logs yet...[/dim]"
