#!/usr/bin/env python3
"""Funniest Error Message for Real Life — laundry edition.

Writes one single-sentence error message (21 words, 120 characters)
about the everyday tragedy of the disappearing washing-machine sock,
complete with a deadpan error code.
"""

import os

# The entry is assembled from its two natural halves so the builder
# function is the single source of truth for the final text.
_ENTRY_PARTS = (
    "ERR_SOCK_404: washer accepted 7 socks and returned 6, so the missing ",
    "one is now legally dead and haunting the lint trap.",
)


def build_entry():
    """Assemble the single-sentence error message from its parts."""
    return "".join(_ENTRY_PARTS)


ENTRY = build_entry()


def main():
    # Guard the entry shape before writing: one sentence, short enough
    # to read as a single error line.
    assert ENTRY.endswith("."), "entry must end with a full stop"
    assert len(ENTRY.split()) <= 25, "entry must stay under 25 words"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
