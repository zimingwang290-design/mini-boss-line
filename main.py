#!/usr/bin/env python3
"""Entry generator: One Line to Your Boss You'd Never Send.

One line, at most 200 characters, naming the exact moment:
the renamed final_v7_REAL file at 6 p.m. on Friday.
"""

import os
from pathlib import Path

MAX_LENGTH = 200
ENTRY_STRING = (
    "Per my last email: you renamed final_v7_REAL at 6 p.m. Friday, "
    "called it 'one tiny tweak,' and I have screenshots and a "
    "resignation draft."
)


def main() -> None:
    assert 1 <= len(ENTRY_STRING) <= MAX_LENGTH
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    output_file = destination / "entry.txt"
    output_file.write_text(ENTRY_STRING, encoding="utf-8")
    output_file.chmod(0o644)
    print(f"Generated entry: {len(ENTRY_STRING)} characters")


if __name__ == "__main__":
    main()
