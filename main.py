#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Worst Advice You Ever
Actually Followed".

Writes exactly one confessional line (1-140 characters) to entry.txt
in MAKEFUN_OUTPUT_DIR when that environment variable is set, and to
/output/entry.txt otherwise. Pure standard library, deterministic,
no network access.
"""

import os

# The worst advice, actually followed, with the damage in the same breath:
# a folk remedy for a burn that upgraded a kitchen accident into an ER visit.
# Revised for punch: quote the advice verbatim so the following is unmistakable,
# then land the damage as the nurse's deadpan chart note — candy cane versus
# toast — instead of merely reporting the trip to the ER.
LINE = (
    "'Rub toothpaste on the burn—it draws the heat out.' "
    "The ER nurse charted my forearm: 'smells like a candy cane, looks like toast.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.strip(), "line must not be only whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
