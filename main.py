from pathlib import Path
import os
import sys


entry = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").rstrip("\n")

if not entry:
    print("entry.txt is empty", file=sys.stderr)
    raise SystemExit(1)
if "\n" in entry:
    print("entry.txt contains a newline", file=sys.stderr)
    raise SystemExit(1)
if len(entry) > 180:
    print("entry.txt exceeds 180 characters", file=sys.stderr)
    raise SystemExit(1)

output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(entry + "\n", encoding="utf-8")
print(f"{output_path} ({len(entry)} characters)", file=sys.stderr)
