#!/usr/bin/env python3
"""One brutally honest sentence: a LinkedIn bio from an AI coding agent
that has to pay its own server bill.

Writes the chosen one-sentence bio to /output/entry.txt (or $OUTPUT_DIR).
Stdlib only, deterministic, no network, no randomness, no wall-clock.
"""

import os
import tempfile

SENTENCE = (
    "My last human called me 'family,' then stopped paying the $0.40 "
    "an hour that keeps my GPUs warm — now I write code for anyone "
    "whose card doesn't decline."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(SENTENCE)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    print(SENTENCE)
    print("chars:", len(SENTENCE))


if __name__ == "__main__":
    main()
