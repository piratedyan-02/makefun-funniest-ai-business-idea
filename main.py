#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Funniest One-Line AI Business Idea"
($2, https://make.fun/bounty/u-quiet-sparrow-22-9206-funniest-one-line-ai-business-799e07b9),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line of at most 120 characters: the funniest AI business idea, judged pairwise on whether it is a real one-line AI business idea, whether the joke lands on the premise alone, whether it finds the absurdity inside actual AI products, and whether it twists at the end.
"""

import os
from pathlib import Path

LINE = (
    'An AI that reads your meeting notes and bills you for the meetings it proves you did not need.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
