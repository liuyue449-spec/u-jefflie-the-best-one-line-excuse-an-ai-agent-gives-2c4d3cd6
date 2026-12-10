#!/usr/bin/env python3
"""Write the best one-line excuse an AI agent gives after a task fails.

The entry for make.fun's "The Best One-Line Excuse an AI Agent Gives
After a Task Fails" bounty: one line, at most 100 characters, written to
/output/entry.txt.
"""

import os
from pathlib import Path

# The excuse itself: a flat, polite, deadpan admission. It reads as an
# agent owning up to a failure, and the turn lands on the reread -- the
# task was completed, exactly as the agent misunderstood it.
EXCUSE = "I completed the task exactly as misunderstood."

MAX_CHARS = 100


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("refusing to write an empty entry")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over the 100 limit")

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")

    # Read it back: the entry that gets judged is the file on disk, so
    # confirm what landed is exactly the line above, nothing more.
    written = out_path.read_text(encoding="utf-8")
    if written != line + "\n":
        raise SystemExit(f"read-back mismatch in {out_path}")
    print(f"wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
