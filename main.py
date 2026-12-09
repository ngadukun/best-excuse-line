"""Funniest excuse for missing a deadline, in a single sentence.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (or next to
this script when the variable is unset). The brief asks for one short
line in a single sentence, so the script refuses to write anything
that is not exactly one sentence.
"""

import os
import sys

LINE = (
    "I missed the deadline because my laptop updated itself, restarted, "
    "and then locked me out with a password I invented in 2019 and "
    "immediately forgot."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    if "  " in LINE or LINE != LINE.strip():
        print("entry must not contain double spaces or stray whitespace",
              file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print("wrote %d-character entry to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
