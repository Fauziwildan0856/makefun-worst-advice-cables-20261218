"""Write the one-line entry for the make.fun worst-advice bounty.

The entry is a single line (1-140 characters, no newline) naming the
worst advice actually followed, with a concrete tally of the damage:
27 plugs, 3 hours, and a TV that changes channels when the kettle boils.

The program writes the entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and asserts it matches
exactly, fits the character gate, contains no newline or carriage
return, and still carries its key artifacts.
"""

import os
from pathlib import Path

ENTRY = (
    "\"Don't label the cables,\" he said. "
    "27 plugs and 3 hours later, "
    "the TV changes channels whenever I boil the kettle."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 140, f"entry length {len(written)} outside 1-140"
    assert "\n" not in written, "entry must be a single line (no newline)"
    assert "\r" not in written, "entry must be a single line (no carriage return)"
    for artifact in ("27 plugs", "3 hours", "changes channels", "kettle"):
        assert artifact in written, f"key artifact missing: {artifact}"


if __name__ == "__main__":
    main()
