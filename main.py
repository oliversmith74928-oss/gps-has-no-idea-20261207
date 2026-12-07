"""Entry for "The GPS Has No Idea Where You Are" (make.fun).

Writes a single joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Deterministic: the output is a fixed string,
so repeated runs produce byte-identical files.
"""

import os

JOKE = (
    "In 200 metres, turn left. Trust me. I have never been more sure "
    "of anything, and I have no idea where we are."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
