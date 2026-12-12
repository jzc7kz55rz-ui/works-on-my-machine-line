"""Confess why it only works on this one machine."""

from pathlib import Path

CONFESSION = "It works on my machine because my machine has the one undocumented env var, three cached miracles, and a timezone that politely lies to the tests."
LIMIT = 200


def checked_confession():
    text = CONFESSION.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("confession must fit the gate")
    return text


def confess():
    log = Path("/output/entry.txt")
    try:
        log.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        log = Path("entry.txt")
    log.write_text(checked_confession(), encoding="utf-8")


if __name__ == "__main__":
    confess()
