#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to /output/entry.txt: the fix for a
broken verification loop. Deterministic: same output on every run, no
clock, no network, no randomness, standard library only.
"""

import os
import tempfile

SENTENCE = (
    "Never call a change done until the project's own tests pass "
    "in a fresh run; if you cannot run them, say exactly what went "
    "unverified."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a reader never sees a half-written sentence,
    # and a crash mid-write leaves the previous entry.txt intact.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(SENTENCE)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
