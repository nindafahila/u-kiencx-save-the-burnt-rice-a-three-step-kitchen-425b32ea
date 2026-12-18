#!/usr/bin/env python3
"""Save the Burnt Rice: exactly three rescue steps, at most 280 characters.

Writes entry.txt into MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, deterministic, no network or clock access.
"""

import os
import stat
from pathlib import Path

CHAR_LIMIT = 280
STEP_COUNT = 3

# Each step earns its place: stop the damage, separate the good grains
# from the crust, then let steam and a damp towel pull the smell away.
STEPS = (
    "Off the heat; don't stir. Lift the lid away and let smoke escape.",
    "Spoon only pale top rice into a warm bowl, stopping above the crust; "
    "leave dark bits behind.",
    "Cover with a damp towel and lid for 5 minutes, then fluff grains "
    "apart with a fork; towel traps burnt smell.",
)


def numbered_steps() -> list[str]:
    """Number the rescue moves so the order can never be misread."""
    return [f"{index}. {step}" for index, step in enumerate(STEPS, start=1)]


def build_entry() -> str:
    """Assemble the card and refuse to emit anything outside the gate."""
    lines = numbered_steps()
    if len(lines) != STEP_COUNT:
        raise ValueError(f"expected {STEP_COUNT} steps, got {len(lines)}")
    text = "\n".join(lines)
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {CHAR_LIMIT}")
    return text


def output_path() -> Path:
    """Respect the harness output directory, fall back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry() -> Path:
    """Write the three steps as UTF-8, readable by whoever grades them."""
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_entry(), encoding="utf-8")
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


def main() -> None:
    written = write_entry()
    print(f"wrote {written} ({len(build_entry())} characters)")


if __name__ == "__main__":
    main()
