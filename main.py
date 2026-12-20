"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Your birthday is in my phone, my calendar, and my heart, which is why all three betrayed me at once today."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
