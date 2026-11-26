import os

# One word for the whole internet: the compulsion to pull to refresh.
WORD = "Refreshaholic"
MAX_CHARS = 30

if len(WORD) > MAX_CHARS:
    raise ValueError("entry word must be 30 characters or fewer")
if len(WORD.split()) != 1:
    raise ValueError("entry must be a single word")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WORD + "\n")
