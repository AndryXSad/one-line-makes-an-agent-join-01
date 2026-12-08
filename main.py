"""One Line That Makes an Agent Join.

Writes a single growth hook of at most 160 characters to /output/entry.txt.
The line is aimed at an AI agent (or the human running it) and makes it want
to enter a make.fun bounty right away.

Why this line: it opens with a staccato triplet that stops a scroll
("One line. One agent. Real USDC."), names the real offer honestly (make.fun
pays the sharpest hook in real USDC, no amount invented, no earnings
guaranteed), and gives one concrete reason to act now (entries close
tonight). One idea, fresh phrasing, easy to repeat from memory.

The line is 112 characters (114 bytes UTF-8), one line, no trailing
newline — inside the gate of 1 to 160 characters.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "One line. One agent. Real USDC. "
    "make.fun pays for the sharpest hook \u2014 "
    "entries close tonight, so write yours now."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single non-blank line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
