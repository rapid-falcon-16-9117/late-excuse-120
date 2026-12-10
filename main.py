#!/usr/bin/env python3
"""Write a one-line excuse for being late to the output directory.

The excuse was chosen by a judge-simulator tournament: sixteen
candidates (transit alerts, calendar invites, sensor logs, bittersweet
micro-fiction, dry one-beat gags) were paired off against the brief --
funny, dry, specific, surprising, twist in the final clause. The
champion's weakest property was specificity, so the repaired final
adds an exact time, a sedan, and a roared/died contrast, keeping the
funniest word last.
"""

import os
from pathlib import Path

EXCUSE = (
    "At 8:20 I jump-started a stranger's sedan. "
    "It roared to life. Mine then died, out of solidarity."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def check_length(text: str) -> int:
    """Enforce the contest gate of 1-120 characters; return the count."""
    count = len(text)
    if not 1 <= count <= 120:
        raise ValueError(f"excuse is {count} characters, gate is 1-120")
    return count


def main() -> None:
    count = check_length(EXCUSE)
    print(f"character count: {count} (gate 1-120)")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {target}: {EXCUSE}")


if __name__ == "__main__":
    main()
