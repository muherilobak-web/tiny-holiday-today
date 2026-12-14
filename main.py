"""Tiny Holiday entry: invents "Second Hello Day".

The whole entry is the single sentence in TEXT below. Running this
module writes that sentence, unchanged, to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output),
with mode 0644 so the grader can read it.
"""

import os
from pathlib import Path

TEXT = (
    "Second Hello Day: greet someone you've already seen today "
    "like you've missed them for years, and mean it more than the first."
)


def main() -> None:
    """Write TEXT to entry.txt in the output directory, mode 0644."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
