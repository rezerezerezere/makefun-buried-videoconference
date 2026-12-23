import os
from pathlib import Path

line = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()
assert "\n" not in line, "entry must be one line"
assert len(line) <= 170, "entry must stay at least 10 characters under the 180 cap"
assert line.startswith("Archaeological.")
assert "videoconference" in line and "beneath the perpetually blinking router" in line
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
print(line)
