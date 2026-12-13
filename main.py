"""Taste of Home: One Line, One Trick — make.fun entry.

Writes a single home recipe line (a named dish plus the one trick that
makes it taste like home) to /output/entry.txt. Deterministic and
self-contained: no network, no input files, no randomness.
"""

import os

LINE = (
    "Grandma's ayam goreng, fried twice \u2014 the second fry in "
    "garlic-scented oil until the skin shatters like glass, and she "
    "always steals the crispiest piece before it reaches the table."
)


def main() -> None:
    # Self-check against the sealed gate before writing: one line,
    # 1-200 characters, not only whitespace. Fail loudly instead of
    # ever writing an invalid entry.
    if not 1 <= len(LINE) <= 200 or LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line must be a single line of 1-200 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
