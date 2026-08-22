from dataclasses import dataclass


@dataclass
class RetryPolicy:
    """Defines how failed executions should be retried."""

    max_attempts: int = 1
    delay_seconds: float = 0.0

    def __post_init__(self) -> None:
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")

        if self.delay_seconds < 0:
            raise ValueError("delay_seconds cannot be negative")

    def should_retry(self, attempt: int) -> bool:
        """Return True when another attempt is allowed."""
        return attempt < self.max_attempts