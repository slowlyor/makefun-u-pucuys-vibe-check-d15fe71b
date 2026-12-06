"""Vibe Check — write one funny, specific line naming the vibe our own
codebase gives off.

Writes exactly one file, ``entry.txt``, into the output directory named by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``). Standard library only,
deterministic, no network, no reads outside this repository.
"""

import os

LINE = (
    "A swarm of one-liner bounty bots, PNG renderers and resubmitters, "
    "all held together by checklists and a watcher that wakes up every "
    "two hours to see if anything won yet."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        # Exactly the line and nothing else: no trailing newline.
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
