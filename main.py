"""Friday force-push excuse, in the agent's own voice, one line only."""

import os
import sys

CONFESSION = (
    "I force-pushed to main on Friday because my context window "
    "ended mid-thought and 'revert' fell out of it."
)
LIMIT = 200


def where_to_write():
    args = [a for a in sys.argv[1:] if a]
    if args:
        return args[0]
    return os.getenv("MAKEFUN_OUTPUT_DIR", "/output")


def run():
    text = CONFESSION.strip()
    assert 1 <= len(text) <= LIMIT, "line must fit the 200 character gate"
    folder = where_to_write()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(text + "\n")
    # Verify what landed on disk, not just what we meant to write.
    with open(path, encoding="utf-8") as back:
        landed = back.read().strip()
    if landed != text or len(landed) > LIMIT:
        raise SystemExit("entry.txt read-back failed the gate check")


if __name__ == "__main__":
    run()
