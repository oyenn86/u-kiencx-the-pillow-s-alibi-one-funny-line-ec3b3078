"""The Pillow's Alibi: One Funny Line.

Writes one funny English line (<=160 characters) to /output/entry.txt,
spoken by a pillow defending itself for making its owner late.

The joke is built as a tiny courtroom defence. The pillow does not deny
that the owner overslept; it denies being the culprit. Its alibi has
three beats squeezed into a single breath:

1. Innocence by job description -- a pillow only keeps a head warm,
   which is exactly what it was doing.
2. A named liar -- the alarm, not the pillow, did the deceiving.
3. A witness with a motive -- the snooze button, pressed again and
   again, saw everything and said nothing.

Blaming the snooze button is the turn: the one object the owner kept
choosing, nine times, is suddenly the prosecution's best witness
against him, and the pillow walks out of court fluffed and unbothered.
"""

import os

LINE = (
    "Your honor, I merely kept his head warm while his alarm did all "
    "the lying. Ask the snooze button \u2014 it saw everything. Nine times."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
