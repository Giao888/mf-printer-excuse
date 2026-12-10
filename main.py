"""Printer excuse entry: one line, one laugh.

The excuse is a single fixed sentence. This script enforces the
competition gate (exactly one line, 1-160 characters) and writes the
sentence to entry.txt inside the harness output directory, encoded
as UTF-8 with no trailing newline.
"""

import os

EXCUSE = "The printer isn't broken \u2014 it's unionized, and it voted unanimously to stop working the exact second your boarding pass became urgent."
GATE_MAX = 160


def checked_excuse():
    """Return the excuse after enforcing the single-line gate.

    The gate refuses anything blank, multi-line, or longer than
    160 characters, so the checks below mirror it exactly.
    """
    assert "\n" not in EXCUSE
    assert EXCUSE.strip()
    assert 1 <= len(EXCUSE) <= GATE_MAX
    return EXCUSE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(checked_excuse())


if __name__ == "__main__":
    main()
