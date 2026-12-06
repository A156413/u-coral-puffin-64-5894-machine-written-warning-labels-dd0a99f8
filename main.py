#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Reads the single warning-label line from entry.txt (kept beside this
script) and writes it to /output/entry.txt, the file the make.fun
program/v1 harness grades. Stdlib only, deterministic, no network,
no randomness, no clock reads: two runs produce the same file.
"""

import os
import sys


def label_path():
    """Absolute path of the entry.txt shipped beside this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def read_label():
    """Return the one warning-label line, stripped of surrounding space."""
    with open(label_path(), "r", encoding="utf-8") as handle:
        return handle.read().strip()


def output_dir():
    """Directory the harness collects the entry from.

    The grader's sandbox provides /output; locally (no /output, or one
    we cannot write) fall back to ./output so a dev run still works.
    """
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".makefun-write-test")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return "/output"


def write_output(label):
    """Write the label to <output>/entry.txt and print it to stdout.

    The file is left world-readable (mode 0644): the grader collects
    the outputs as another user than the one the program runs as.
    """
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(label)
    os.chmod(path, 0o644)
    print(label)


def main():
    label = read_label()
    if not label:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if len(label) > 200:
        print("label is over the 200-character gate", file=sys.stderr)
        return 1
    write_output(label)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
