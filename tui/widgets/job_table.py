"""Job queue table widget for the advanced mode."""

from textual.widgets import DataTable
from scraper.config import ScraperJob


class JobQueueTable(DataTable):
    """Display a table of scraping jobs with status tracking."""

    CURSOR_TYPE = "row"

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.jobs: dict[str, ScraperJob] = {}

    def on_mount(self) -> None:
        """Set up table columns."""
        self.add_columns(
            "Job ID",
            "Title",
            "Progress",
            "Status",
            "Chapters",
            "ETA",
        )

    def add_job(self, job: ScraperJob) -> None:
        """Add a job to the table."""
        self.jobs[job.job_id] = job
        eta = self._estimate_eta(job)
        self.add_row(
            job.job_id[:8],
            job.title,
            f"{job.progress_percent}%",
            job.status,
            f"{job.chapters_completed}/{job.total_chapters}",
            eta,
            key=job.job_id,
        )

    def update_job(self, job: ScraperJob) -> None:
        """Update a job's status in the table."""
        self.jobs[job.job_id] = job
        eta = self._estimate_eta(job)

        # Find and update the row
        for idx, key in enumerate(self.rows):
            if key == job.job_id:
                self.update_cell(idx, "Progress", f"{job.progress_percent}%")
                self.update_cell(idx, "Status", job.status)
                self.update_cell(idx, "Chapters", f"{job.chapters_completed}/{job.total_chapters}")
                self.update_cell(idx, "ETA", eta)
                break

    def remove_job(self, job_id: str) -> None:
        """Remove a job from the table."""
        if job_id in self.jobs:
            del self.jobs[job_id]
            # Rebuild the table
            self.clear()
            for job in self.jobs.values():
                self.add_job(job)

    def get_selected_job(self) -> ScraperJob | None:
        """Get the currently selected job."""
        if self.cursor_row < 0:
            return None
        keys = list(self.rows)
        if self.cursor_row < len(keys):
            job_id = keys[self.cursor_row]
            return self.jobs.get(job_id)
        return None

    def _estimate_eta(self, job: ScraperJob) -> str:
        """Estimate time remaining for a job."""
        if job.status == "completed":
            return "Done"
        elif job.status == "failed":
            return "Failed"
        elif job.chapters_completed == 0:
            return "--:--"
        else:
            # Simple estimation: time_per_chapter * remaining_chapters
            # (In real implementation, track actual timings)
            remaining = job.total_chapters - job.chapters_completed
            estimated_secs = remaining * 3  # rough estimate: ~3 sec per chapter
            mins = estimated_secs // 60
            secs = estimated_secs % 60
            return f"{mins:02d}:{secs:02d}"
