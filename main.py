"""The Printer's Defence entry.

Writes one first-person excuse from the office printer to entry.txt
in the output directory (MAKEFUN_OUTPUT_DIR if set, else /output).
"""

import os

# The printer has seen this filename before, and it knows how this ends.
LINE = (
    "Sorry I jammed — I saw FINAL_v9_REAL_THIS_ONE and needed a minute. "
    "We both know v10 is coming before this deadline."
)


def main() -> None:
    # The gate accepts 1 to 200 characters; fail loudly rather than
    # silently ship a line the judge would never see.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
