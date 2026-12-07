"""Entry program: print the one-line excuse and write it to the output dir.

Reads entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: the current directory).
SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry must be 1-180 characters, got {len(text)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
