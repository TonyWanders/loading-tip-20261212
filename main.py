"""Loading screen tip entry for make.fun.

Writes one fixed tip for surviving everyday adult life. The text never
changes, so every run leaves exactly the same bytes behind.
"""

import os
import sys

TIP = (
    "Tip: Go to bed early to lower the difficulty; tomorrow's final "
    "boss is you, hungry, holding yesterday's unpaid bill."
)


def check_tip(tip):
    # Brief cap: one sentence of at most 25 words. Scorer gate: the
    # written text must be 1 to 160 characters and not only whitespace.
    if not 1 <= len(tip.split()) <= 25:
        raise ValueError("tip must be at most 25 words")
    if not 1 <= len(tip) <= 160 or not tip.strip():
        raise ValueError("tip must be 1 to 160 characters of real text")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence")


def main():
    check_tip(TIP)
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        target = os.path.join(folder, "entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
