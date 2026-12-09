"""A one-line excuse for walking in late.

The premise: the alarm clock is not malfunctioning, the relationship
is. I sat down with it, tried to reach an agreement, and the morning
traffic watched the whole negotiation unfold. Two tired excuses --
the alarm and the traffic -- are folded into a single scene, so the
sentence sounds like something someone would really say while
slipping into a meeting late, instead of a joke that explains
itself. One sentence, one line, no links, no addresses.

Running this file prints the excuse and also saves it to
/output/entry.txt, where the grader looks for it. The output never
changes between runs: nothing is random, nothing reads the clock,
nothing touches the network.
"""

import sys
from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")

# The excuse is kept in two halves so the semicolon join stays
# visible in one place.
OPENING = "My alarm and I are in couples therapy"
CLOSING = "it rang, I negotiated, and traffic witnessed the whole thing"

LOWER_BOUND = 1
UPPER_BOUND = 140


def compose() -> str:
    """Join the two halves into the single delivered sentence."""
    return f"{OPENING}; {CLOSING}."


def check(line: str) -> str:
    """Refuse anything the contest gate would refuse, loudly."""
    if not isinstance(line, str):
        raise TypeError("the excuse has to be text")
    stripped = line.strip()
    if not stripped:
        raise ValueError("the excuse cannot be empty")
    if line != stripped:
        raise ValueError("the excuse cannot start or end with a space")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse has to fit on one line")
    size = len(line)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        raise ValueError(
            f"the excuse must be {LOWER_BOUND}-{UPPER_BOUND} characters, "
            f"it is {size}"
        )
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("the excuse cannot smuggle in a link")
    if stripped[-1] not in ".!?":
        raise ValueError("the excuse has to end like a finished sentence")
    return line


def deliver(line: str) -> None:
    """Save the excuse for the grader and show it on stdout."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(line, encoding="utf-8")
    saved = ENTRY_PATH.read_text(encoding="utf-8")
    if saved != line:
        raise ValueError("the saved excuse does not match the spoken one")
    sys.stdout.write(line + "\n")


def main() -> int:
    deliver(check(compose()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
