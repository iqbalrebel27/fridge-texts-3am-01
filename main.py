#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one-line entry generator.

Writes entry.txt (exactly one line, UTF-8, <=200 characters) into
MAKEFUN_OUTPUT_DIR if set, otherwise ./output/.
"""
import os
from pathlib import Path

ENTRY = (
    "you stand in my light at 3am, whisper 'just water,' and leave with cake. "
    "i don't mind. i just wish you'd say goodnight."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
