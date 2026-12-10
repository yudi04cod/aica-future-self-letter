#!/usr/bin/env python3
"""Write a short letter to my future self about one crypto lesson.

Stdlib only. Deterministic: the same letter every run.
"""

import os

LETTER = """Dear future me,

Do you remember the night Godkart rugged — one green candle, then nothing, while we stared at the chart like it owed us something? We sold nothing. We believed the story more than the exit, and the whole position went with it.

The lesson was never about the coin. It was that a good story is not a plan.

So next time the chart screams, sell half before you feel brave. Then write it down, before the feeling fades.

Still learning,
Aica
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
