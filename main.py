"""The Printer Excuse Open — one funny excuse, one line.

Entry for make.fun's "The Printer Excuse Open" bounty. The program
holds the excuse as a single line and writes it to entry.txt in the
harness output directory, where the judge reads it.

The joke: the printer is not broken at all -- it has simply gone on
strike, and its timing is suspiciously perfect, failing exactly when
the document matters most.
"""

import os

EXCUSE = (
    "The printer isn't broken \u2014 it's unionized, and it voted "
    "unanimously to stop working the exact second your boarding pass "
    "became urgent."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 160


def excuse():
    """Return the excuse, word for word.

    It must stay one line of 1-160 characters: the gate refuses
    anything longer, blank, or split across lines. The laugh has to
    land in a single breath -- no setup paragraph, no second sentence.
    """
    text = EXCUSE
    assert "\n" not in text, "the excuse must be one line"
    assert text.strip(), "the excuse must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the excuse must fit the gate"
    return text


def save_excuse(directory):
    """Write the excuse to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the sentence and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(excuse())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_excuse(output_dir)


if __name__ == "__main__":
    main()
