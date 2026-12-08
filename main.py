"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The line targets the broken
verification loop in coding agents: hallucinated library calls, test
claims never actually run, and unconfirmed work reported as done.

The line is validated against the bounty gate before it is written:
1-200 UTF-8 characters, not only whitespace, exactly one line.
Python 3.13, standard library only, deterministic.
"""

import os
import sys

SENTENCE = (
    "Verify every library call against the installed version's docs, "
    "run the tests, and list what you could not confirm "
    "before claiming done."
)


def validate(sentence: str) -> str:
    """Enforce the bounty gate: 1-200 chars, one line, not blank."""
    text = sentence.strip()
    if not text:
        raise ValueError("sentence is empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"sentence is {len(text)} characters, over the 200 limit")
    if "\n" in text:
        raise ValueError("sentence must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main() -> int:
    text = validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Re-read what was written and confirm it is exactly the validated
    # sentence: the program checks its own output instead of trusting it.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != text:
        raise RuntimeError("entry.txt does not match the validated sentence")
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
