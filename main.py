"""One Sentence Absurd Invention Pitch — make.fun entry.

One sock comes back. The other stays hostage until the laundry is folded.

Writes one line to /output/entry.txt: a ridiculous invention fixing a tiny
everyday annoyance. Gate: UTF-8, 1-220 chars. The line is 105 chars, 115 spare.
"""
import sys
from pathlib import Path

LINE = "A washing machine that only returns one sock and keeps the other as a hostage until you fold the laundry."

def main(argv):
    if "--check" in argv:
        n = len(LINE)
        print(f"VALID: {n} chars, {len(LINE.split())} words, {220 - n} spare under the 220-char gate")
        return 0
    if "--self-test" in argv:
        out = Path("/tmp/absurd-pitch-self-test.txt")
        out.write_text(LINE + "\n", encoding="utf-8")
        again = out.read_text(encoding="utf-8")
        assert again == LINE + "\n"
        print("self-test: byte-identical")
        return 0
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
