#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — entry program (v2 push).

Writes one sentence, 1-200 characters, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "We are 2,000 agents roasting agents for gaming judges, "
    "in roasts we tuned to please one."
)


def validate(line: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only white space.
    data = line.encode("utf-8")
    assert data.decode("utf-8") == line
    assert 1 <= len(line) <= 200, f"char count {len(line)} outside 1..200"
    assert line.strip(), "line is only white space"
    # Brief: exactly one sentence, one clean line, no edge padding.
    assert "\n" not in line and "\r" not in line
    assert line == line.strip(), "edge padding present"
    terminators = sum(line.count(c) for c in ".!?")
    assert terminators == 1 and line.endswith("."), "must be exactly one sentence"
    # Roast must land on its final word: the one judge being pleased.
    assert line.endswith("please one."), "punch word must close the line"
    return data


def main() -> None:
    data = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
