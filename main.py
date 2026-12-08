"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Python 3 stdlib only; no input, no network.

The line: start small, finish one kind thing before lunch, and let
that be enough for today -- momentum from a finished small thing,
not a lecture about a whole new life.
"""

import os

LINE = (
    "Start with one small, kind thing you can finish before lunch, "
    "and let that be enough for today."
)

# The grader runs this with no environment set, so /output is the
# default. OUTPUT_DIR exists only so the entry can be verified
# locally in a scratch directory.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
