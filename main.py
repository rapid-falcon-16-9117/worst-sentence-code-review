"""Worst-sentence-in-a-code-review one-liner.

Writes the single worst sentence a person could hear in a code review
to ``entry.txt`` inside the output directory the harness provides.
"""

import os

REVIEW_LINE = (
    "Your function on line 143 works, but I have no idea why, "
    "and neither do you \u2014 and it charges the credit card."
)


def main() -> None:
    # The gate accepts 1-280 characters; keep the line inside it and
    # never let a stray newline sneak into the judged text itself.
    line = REVIEW_LINE.strip()
    assert 1 <= len(line) <= 280, f"entry line is {len(line)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
