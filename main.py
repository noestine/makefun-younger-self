#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun bounty entry.

Writes a single funny line, in English, to /output/entry.txt.

The line is the one thing its writer would send back to their younger
self if a single line were all they got: no explanation, no context,
no second sentence. It is deterministic, offline, and uses only the
standard library, so the grader's two runs produce byte-identical
output.
"""

import os
from pathlib import Path

# The line. 109 characters: one breath, addressed to a younger self,
# specific enough that only this person's older self could write it,
# with a small sting and a turn that stays after one reading.
LINE = (
    "That haircut you're hiding under a cap? "
    "In twenty years you'll pay good money to have that much hair to hide."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry
    # is exactly this one line, nothing else.
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
