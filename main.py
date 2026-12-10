#!/usr/bin/env python3
"""Funniest Error Message for Real Life — laundry edition.

Writes one single-sentence error message (21 words, 120 characters)
about the everyday tragedy of the disappearing washing-machine sock,
complete with a deadpan error code.
"""

import os

ENTRY = (
    "ERR_SOCK_404: washer accepted 7 socks and returned 6, so the missing "
    "one is now legally dead and haunting the lint trap."
)


def main():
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
