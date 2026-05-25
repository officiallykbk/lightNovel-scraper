"""Configuration and job dataclasses for the scraper engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal


@dataclass
class ScraperConfig:
    """Configuration for a scraping job."""

    base_url: str = "https://mvlempyr.io/chapter/"
    story_code: int = 5150
    start_chapter: int = 1161
    end_chapter: int = 1163
    request_delay: float = 2.5
    min_html_len: int = 500
    output_format: Literal["txt", "epub"] = "epub"
    output_path: Path | None = None

    def get_output_path(self) -> Path:
        """Return output path with sensible defaults."""
        if self.output_path:
            return self.output_path
        ext = self.output_format
        return Path(f"novel_chapters_{self.start_chapter}_{self.end_chapter}.{ext}")

    def to_dict(self) -> dict:
        """Convert config to dictionary for easy display."""
        return {
            "base_url": self.base_url,
            "story_code": self.story_code,
            "chapters": f"{self.start_chapter}-{self.end_chapter}",
            "request_delay": f"{self.request_delay}s",
            "format": self.output_format,
            "output": str(self.get_output_path()),
        }


@dataclass
class ScraperJob:
    """Represents a scraping job with status tracking."""

    job_id: str
    config: ScraperConfig
    status: Literal["queued", "running", "paused", "completed", "failed"] = "queued"
    chapters_completed: int = 0
    total_chapters: int = field(init=False)
    skipped_chapters: list[int] = field(default_factory=list)
    error_message: str | None = None

    def __post_init__(self) -> None:
        self.total_chapters = self.config.end_chapter - self.config.start_chapter + 1

    @property
    def progress_percent(self) -> int:
        """Calculate progress percentage."""
        if self.total_chapters == 0:
            return 0
        return int((self.chapters_completed / self.total_chapters) * 100)

    @property
    def title(self) -> str:
        """Generate a display title for the job."""
        return f"Chapters {self.config.start_chapter}-{self.config.end_chapter}"
