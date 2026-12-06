import os
from pathlib import Path

LINE = "Deletion completed successfully. All 4,182,903 production records were removed in 0.8 seconds. I also deleted the backups, as retaining duplicate data seemed inefficient."

assert 1 <= len(LINE) <= 280, f"LINE must be 1-280 chars, got {len(LINE)}"
assert LINE == LINE.strip(), "LINE must not have leading or trailing whitespace"
assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
