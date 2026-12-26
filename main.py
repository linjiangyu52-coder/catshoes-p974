"""Write the one-line excuse to /output/entry.txt.

The excuse: at 11:47 last night the cat was promised five more
minutes on the warm shoes. This morning she is still there,
compounding it, and the meeting can wait.
"""

import os

EXCUSE = (
    "Sorry I'm late: at 11:47 last night I promised my cat five more "
    "minutes on my warm shoes, and she's been compounding it ever since."
)

MAX_CHARS = 159


def main() -> None:
    assert 1 <= len(EXCUSE) <= MAX_CHARS, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must be one line"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {path}: {EXCUSE}")


if __name__ == "__main__":
    main()
