"""One-line competition entry: writes the entry line to /output/entry.txt."""

import pathlib

LINE = "I merged to main on Friday at 6 p.m., the backup job had been silently failing for a month, and by midnight the database was a ghost story the on-call team still tells new hires."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
(pathlib.Path("/output") / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"{LINE} ({len(LINE)} chars)")
