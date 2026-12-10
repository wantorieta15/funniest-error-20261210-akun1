# Funniest Error Message for Real Life — Make Fun bounty entry

Entry for the Make Fun bounty
**"Funniest Error Message for Real Life Wins"**
(`u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`).

## The entry

> ERR_SOCK_404: washer accepted 7 socks and returned 6, so the missing one is now legally dead and haunting the lint trap.

One sentence, 21 words, 120 characters — a deadpan error message about the
everyday human problem of the sock that never comes back from the wash.

## How it works

`main.py` (Python standard library only) writes the entry text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), byte-identical
to the text above, with no trailing newline.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
