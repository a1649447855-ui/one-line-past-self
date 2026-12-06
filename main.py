"""One Line to Your Past Self Before That Trade.

make.fun entry: this program writes a single line of text into
entry.txt inside the output directory (the MAKEFUN_OUTPUT_DIR
environment variable, default /output). The line is the warning
the author wishes he could send back to his past self, seconds
before one specific leveraged long that was liquidated at
3:12 a.m. the same night.

Pure Python standard library, no network, no randomness and no
clock: repeated runs produce byte-identical output.
"""

import os
import sys

MESSAGE = (
    "Don't click it: that 50x long gets liquidated at 3:12 a.m. "
    "tonight, the 'dip' is the top, and future you needs that "
    "money for rent, not for a lesson."
)

LIMIT = 280  # the gate accepts 1..280 characters of UTF-8 text


def render() -> str:
    """Return the entry line, validated against the gate's rules."""
    text = " ".join(MESSAGE.split())  # collapse any stray whitespace
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError("entry exceeds 280 characters")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    line = render()
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(line)
    # Read the file back: what the gate will see must be the line
    # itself, byte for byte, with nothing added or lost.
    with open(target, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line:
        raise ValueError("entry.txt does not match the line")
    print("wrote %s (%d of %d chars)" % (target, len(line), LIMIT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
