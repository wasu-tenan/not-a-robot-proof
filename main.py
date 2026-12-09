"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence proving its writer is a human: at 2:47am the writer
typed their password into the username field, failed the CAPTCHA twice,
and still blamed the Wi-Fi like a professional. Only a human fails the
robot test, makes that slip, and then blames the router for it.
"""

import os
from pathlib import Path

ENTRY = (
    "At 2:47am I typed my password into the username field, "
    "failed the CAPTCHA twice, and still blamed the Wi-Fi like a professional."
)


def main() -> None:
    words = ENTRY.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, over the 25-word cap")
    if not 1 <= len(ENTRY) <= 250:
        raise ValueError(f"entry is {len(ENTRY)} chars, outside the 1-250 gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
