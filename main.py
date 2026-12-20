"""Funniest one-line excuse for forgetting a birthday. make.fun entry."""
import os
from pathlib import Path

# One comedy line: a triple-redundant memory system fails as one.
LINE = (
    "Your birthday was stored in my phone, my calendar and my heart,"
    " which is exactly why all three of them conspired against me today"
    " and not one of them spoke up."
)

dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(LINE, encoding="utf-8")
