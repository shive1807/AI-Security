
from dataclasses import dataclass


@dataclass
class SecurityResult:
    safe: bool
    reason: str
    matched_pattern: str | None = None
