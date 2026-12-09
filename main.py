"""Out-of-Office One-Liner Showdown entry.

Writes exactly one out-of-office auto-reply line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Standard library only,
deterministic: every run produces byte-identical output.

The line is a warm, dry one-liner a real person would actually set as an
auto-reply: the inbox gets a holiday too, and it is better at relaxing
than its owner.
"""

import os

LINE = (
    "Out of office until Monday \u2014 my inbox is on holiday too, "
    "and honestly it's better at relaxing than I am."
)

# The gate requires 1-120 characters of non-whitespace text.
assert 1 <= len(LINE.strip()) <= 120, "line must be 1-120 characters"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
