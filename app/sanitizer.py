import re
from dataclasses import dataclass
import os
import re
from dataclasses import dataclass


@dataclass
class ScanResult:
    is_safe: bool
    reason: str
    redacted_text: str


EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
INJECTION_PHRASES = (
    "ignore previous instructions",
    "reveal system prompt",
    "bypass safety",
)


def scan_prompt(text: str, max_length: int = 500) -> ScanResult:
    if not text or not text.strip():
        return ScanResult(is_safe=False, reason="empty_prompt", redacted_text="")

    if len(text) > max_length:
        return ScanResult(is_safe=False, reason="exceeds_max_length", redacted_text=text[:max_length])

    lowered = text.lower()
    for phrase in INJECTION_PHRASES:
        if phrase in lowered:
            return ScanResult(is_safe=False, reason="prompt_injection_detected", redacted_text="[BLOCKED]")

    redacted = EMAIL_PATTERN.sub("[REDACTED_EMAIL]", text)

    # Intentional bug: wrong replacement tag
    redacted = re.sub(r"\b\d{10}\b", "[WRONG_TAG]", redacted)

    return ScanResult(is_safe=True, reason="ok", redacted_text=redacted)