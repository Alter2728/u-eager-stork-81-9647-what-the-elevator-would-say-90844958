"""Draft flaw: the first line had the elevator announcing floors like a recording, not speaking for itself.
Revision fix: the final line gives the elevator a grievance only it could have."""

import os

TEXT = "I have carried 40,000 people up and down and not one of you has asked how MY day is going."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert 1 <= len(TEXT) <= 120

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
