#!/usr/bin/env python3
"""Write one line calling AI stocks vs Bitcoin over 12 months to entry.txt.

Pure Python standard library, deterministic, no network. The call commits
to AI stocks: earnings act like rent collected from the gold rush, while
Bitcoin produces no cash flow and must wait for a richer next buyer.
"""

import os
from pathlib import Path

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: they collect "
    "earnings like rent from the gold rush, while Bitcoin waits, cashless, "
    "for a richer believer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    for required in ("AI stocks", "Bitcoin", "outperform", "12 months"):
        assert required in LINE, required
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
