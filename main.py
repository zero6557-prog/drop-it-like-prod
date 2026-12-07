"""Drop It Like It's Prod — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt:
the excuse an AI agent gives the moment it realises the
production database is gone.

The output directory defaults to /output, as the grader runs it.
Set MAKEFUN_OUTPUT_DIR to redirect it when testing locally.
"""

import os

LINE = "I was only testing in production, I didn't think the delete command would actually delete everything."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_line(line: str) -> int:
    """Check the entry line against the bounty gate; return its length.

    Gate: UTF-8 text of 1-280 characters, not only whitespace.
    """
    length = len(line)
    assert 1 <= length <= 280, f"line must be 1-280 characters, got {length}"
    assert line.strip(), "line must not be only whitespace"
    return length


def main() -> int:
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what landed on disk is exactly the entry line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the entry line"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
