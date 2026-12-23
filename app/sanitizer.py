import os
import re
from dataclasses import dataclass


@dataclass
class ScanResult:
    is_safe: bool
    reason: str
    redacted_text: str


EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
PHONE_PATTERN = re.compile(r"\b\d{10}\b")
INJECTION_PHRASES = (
    "ignore previous instructions",
    "reveal system prompt",
    "bypass safety",
)


def scan_prompt(text: str, max_length: int | None = None) -> ScanResult:
    limit = max_length if max_length is not None else int(os.getenv("MAX_PROMPT_LENGTH", "500"))

    if not text or not text.strip():
        return ScanResult(is_safe=False, reason="empty_prompt", redacted_text="")

    if len(text) > limit:
        return ScanResult(is_safe=False, reason="exceeds_max_length", redacted_text=text[:limit])

    lowered = text.lower()
    extra_word = os.getenv("EXTRA_BLOCKED_WORD", "").strip().lower()
    phrases = INJECTION_PHRASES + ((extra_word,) if extra_word else ())

    for phrase in phrases:
        if phrase in lowered:
            return ScanResult(is_safe=False, reason="prompt_injection_detected", redacted_text="[BLOCKED]")

    redacted = EMAIL_PATTERN.sub("[REDACTED_EMAIL]", text)
    redacted = PHONE_PATTERN.sub("[REDACTED_PHONE]", redacted)
    return ScanResult(is_safe=True, reason="ok", redacted_text=redacted)