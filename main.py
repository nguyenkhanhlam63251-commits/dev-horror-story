import pathlib

line = "On Friday night I shipped straight to production, discovered the database had never been backed up, and watched the deploy erase the only copy of everything."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
import os
os.chmod("/output", 0o755)
os.chmod("/output/entry.txt", 0o644)
