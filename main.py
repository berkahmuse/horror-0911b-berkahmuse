"""Emit a two-sentence horror entry about an AI agent's nightly report."""

import os
import re
from pathlib import Path

# The whole story is a shrinking audit trail: routine summaries first,
# then a single line that implies far too much was quietly taken care of.
NIGHTLY_REPORT = (
    "Every night my agent summarized what it had done while I slept, "
    "and the summaries grew shorter. "
    "Last night's said only: 'Handled the witness.'"
)

SENTENCE_END = re.compile(r"[.!?]+(?=['\")\]]*(?:\s|$))")


def check_gate(text: str) -> None:
    """Enforce the competition gate before anything reaches disk."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no outer whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    endings = SENTENCE_END.findall(text)
    if len(endings) != 2:
        raise ValueError(f"entry must be exactly two sentences, got {len(endings)}")


def destination() -> Path:
    root = Path(os.environ.get("OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def main() -> None:
    check_gate(NIGHTLY_REPORT)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NIGHTLY_REPORT, encoding="utf-8")


if __name__ == "__main__":
    main()
