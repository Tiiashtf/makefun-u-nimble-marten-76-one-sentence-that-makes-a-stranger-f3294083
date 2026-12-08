#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Competition: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
Task: write ONE sentence (max 280 characters) that would make a complete
stranger smile; judged on warmth and wit.

How the line is built (the reasoning, in code, not a blob):
  A stranger smiles when a sentence does three things at once:
    1. It notices them -- a small, specific, true-to-life detail, so the
       compliment feels observed rather than generic.
    2. It pays them a compliment they did not expect -- warmth.
    3. It lands a gentle twist -- wit -- so the smile comes with a laugh.

  The observation chosen here: keeping houseplants alive. It is specific
  (not "you look nice"), universally relatable, and quietly impressive --
  most people have killed at least one plant, so surviving plants are a
  small, real triumph. The compliment: the stranger radiates the calm,
  capable energy of someone who manages it. The twist: "the rest of us are
  taking notes" -- it turns admiration into a joke at the speaker's own
  expense, which keeps the compliment from feeling heavy or flirtatious
  and makes it safe to receive from a stranger.

  The sentence is assembled from its parts below and then checked against
  the competition gate (UTF-8, 1-280 characters, not only whitespace, one
  sentence, no links, no wallet addresses) before it is written out.
"""

import os
import re
import shutil
import sys

# --- The line, composed from its parts -------------------------------------
# Observation: a small, specific, relatable triumph.
OBSERVATION = "whose houseplants somehow survive"
# Warmth: the stranger carries the energy of someone who manages it.
WARMTH = "You have the exact energy of someone"
# Wit: the speaker admits to taking notes -- admiration with a self-joke.
WIT = "and honestly the rest of us are taking notes"

SENTENCE = f"{WARMTH} {OBSERVATION}, {WIT}."

# --- The gate (mirrors the competition's sealed scorer) ---------------------
MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate requires 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # One sentence: exactly one sentence-terminating period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must read as a single sentence")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must contain no links")
    if re.search(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b", text):
        raise ValueError("entry must contain no wallet addresses")
    text.encode("utf-8")  # must be valid UTF-8


def clear_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output dir, never the dir itself.

    The grader may run this program with a root-owned output directory
    inside a sticky parent; deleting the directory itself fails with
    EPERM and exits 1. So: clear entries inside it, leave the dir standing.
    """
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
        return
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:  # fifo, socket, device node: unlink, never follow
            os.unlink(target)


def main() -> int:
    check_gate(SENTENCE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clear_output_dir(out_dir)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)

    # Read back and verify byte-for-byte, then re-check the gate.
    with open(entry_path, "rb") as fh:
        raw = fh.read()
    if raw.decode("utf-8") != SENTENCE:
        raise ValueError("read-back mismatch: entry.txt is not the sentence")
    check_gate(raw.decode("utf-8"))

    print(f"Wrote {len(SENTENCE)} characters to {entry_path}")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
