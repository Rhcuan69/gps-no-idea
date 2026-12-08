"""GPS entry: one joke line, written to /output/entry.txt.

The joke: a GPS unit, calm and confident, directing a lost driver into a
cornfield and then declaring the cornfield itself is the destination.
Pure stdlib; deterministic; no network access.
"""

import os

LINE = (
    "In 400 metres, turn left into the cornfield. "
    "Your destination is on the right. It is also a cornfield."
)


def main() -> None:
    # Gate: entry.txt must be 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
