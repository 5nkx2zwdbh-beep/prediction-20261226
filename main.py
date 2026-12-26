#!/usr/bin/env python3
"""Make.fun 2030 everyday-life prediction entry generator.

This script writes a single, safe-for-work prediction about ordinary human life
in 2030 to entry.txt. The chosen prediction focuses on digital etiquette: as
AI-polished writing becomes the effortless default, spotless messages start to
feel impersonal, flipping a tiny spelling mistake into a quiet proof of care.

This beats generic 2030 entries about flying cars, robot maids, or neural chips
because it extrapolates a habit people already recognize today—softening text
with lowercase letters or removing overly polished phrasing to sound human.
A specific, mundane social ritual is funnier and far more eerily plausible than
grand sci-fi hardware predictions.
"""

import os
from pathlib import Path

# Revision: Grounded "flawless text" in a specific occasion ("birthday text")
# and tightened "manually add one small typo" to "go back and add one clumsy typo"
# for a sharper, more vivid everyday habit.
LINE = (
    "By 2030, spotless grammar in a birthday text will feel cold, so polite friends "
    "will go back and add one clumsy typo to prove they cared enough to type it themselves."
)


def check_line(line: str) -> None:
    """Validate that the entry meets contest length and content constraints."""
    assert isinstance(line, str) and line.strip(), "LINE must be non-empty"
    assert len(line) <= 180, f"LINE exceeds 180 characters ({len(line)})"
    assert "2030" in line, "LINE must mention the year 2030"
    assert "typo" in line.lower(), "LINE must include the keyword 'typo'"


def main() -> None:
    """Validate LINE and write it to entry.txt in the configured output folder."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
