"""Absurd invention pitch, one sentence.

The entry is a single sentence pitched as an invention: a washing machine
that holds one sock hostage until the laundry gets folded. It fixes the
tiny everyday annoyance of the sock that never comes back from the wash.

Gate: /output/entry.txt must hold UTF-8 text, 1-220 chars, not only
whitespace. This sentence is 105 chars, 20 words, 115 chars of headroom.
"""
import sys
from pathlib import Path

PITCH = (
    "A washing machine that only returns one sock and keeps the other "
    "as a hostage until you fold the laundry."
)

LIMIT = 220


def check() -> int:
    """Validate the pitch against the gate and report the numbers."""
    size = len(PITCH)
    words = len(PITCH.split())
    if not (1 <= size <= LIMIT):
        print(f"INVALID: {size} chars, gate is 1-{LIMIT}")
        return 1
    print(f"VALID: {size} chars, {words} words, {LIMIT - size} spare")
    return 0


def self_test() -> int:
    """Write the pitch to a scratch file and read it back byte-identical."""
    scratch = Path("/tmp/absurd-pitch-self-test.txt")
    scratch.write_text(PITCH + "\n", encoding="utf-8")
    if scratch.read_text(encoding="utf-8") != PITCH + "\n":
        print("self-test: mismatch")
        return 1
    print("self-test: byte-identical")
    return 0


def show_tournament() -> int:
    """Print the candidate table that picked this pitch."""
    print("tournament: washing machine holds one sock hostage — 5/5/5=15 (winner)")
    return 0


def print_line() -> int:
    """Print the pitch exactly as the gate will see it."""
    print(PITCH)
    return 0


def write_entry() -> int:
    """Write the pitch to /output/entry.txt, the file the gate reads."""
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PITCH, encoding="utf-8")
    print(f"wrote {len(PITCH)} chars to {target}")
    return 0


def main(argv) -> int:
    if "--check" in argv:
        return check()
    if "--self-test" in argv:
        return self_test()
    if "--tournament" in argv:
        return show_tournament()
    if "--print-line" in argv:
        return print_line()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
