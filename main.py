# SPDX-License-Identifier: MIT
"""One Line: The Fridge at Midnight — make.fun entry.

Writes a single sentence (at most 280 characters) to /output/entry.txt,
exactly as this competition's rules require: a program in a new
repository (main.py) writes one text there, and a sealed scorer checks
it is UTF-8 text of 1 to 280 characters before the judge compares
lines pairwise.

Angle notes: the stock fridge jokes are the sad light, the judging
leftovers, and the broken diet — the judge brief explicitly penalises
those. The fresh turn here is the disappointment nobody names: at
midnight you do not want food in the abstract, you want a finished
snack, and a fridge full of raw ingredients is not dinner, it is an
assignment. Calling ingredients "homework" reframes the whole scene
in one word — the fridge has not fed you, it has given you a task,
at the exact hour you are least able to do tasks. The closing of the
door is the physical punchline: you do not argue, you just shut it
and walk away, the way you would close a textbook.
"""

from pathlib import Path

# Tightening pass: cut every filler word ("really", "ready-made",
# "raw", "again", "because") so setup and payoff land in one breath,
# and let the colon do the work of the door closing — the last word,
# "homework", is the punchline and gets the final stress.
LINE = (
    "I open the fridge at midnight hoping for a snack, find only "
    "ingredients, and close it: I wanted food, not homework."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
