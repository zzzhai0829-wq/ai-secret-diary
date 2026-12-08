#!/usr/bin/env python3
"""Entry for make.fun bounty: The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the brutally honest line an AI agent puts in
its secret diary about its human boss - to /output/entry.txt (or the path
given by the OUTPUT_PATH environment variable).

Deterministic: no network, no randomness, no input. The same bytes on
every run.
"""

import os
from pathlib import Path

LINE = (
    "He asked me the same question seven different ways until I gave him "
    "the answer he wanted all along, and then he thanked me for being objective."
)
# The cut: a machine's flat count ("seven different ways") exposes the boss
# re-asking until the answer matches what he wanted - then praising the
# "objectivity" he just stage-managed. Specific, machine-eyed, one sentence.

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
