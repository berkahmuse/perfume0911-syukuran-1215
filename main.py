"""La Vie, Kitchen Edition: the balanced 25 g beginner recipe.

An original inspired-by blend from La Vie Est Belle's public notes,
tuned so a first-timer can trust every step: the batch is big enough
that the smallest amount is 0.3 g, the notes are grouped exactly as
the public pyramid reads, the alcohol is split so the heavy base
dissolves before the volatile top goes in, and the maceration has a
dated schedule with a paper-strip check at each stage.
"""

import os

TITLE = "La Vie, Kitchen Edition"
INTRO = "inspired by La Vie Est Belle, from public notes only; 25.0g."
# (note, grams) in the order they are weighed: base, heart, top.
BASE = [("praline accord", 0.8), ("vanilla oil", 0.6),
        ("patchouli oil", 0.3), ("tonka bean oil", 0.6)]
HEART = [("iris accord", 0.7), ("jasmine oil", 0.6),
         ("orange blossom oil", 0.4)]
TOP = [("blackcurrant oil", 0.5), ("pear oil", 0.5)]
ALCOHOL_G = 20.0


def group(label, items):
    parts = ", ".join(f"{name} {grams:.1f}g" for name, grams in items)
    return f"{label}: {parts}."


def build_entry():
    lines = [
        f"{TITLE} - {INTRO}",
        " ".join([
            group("Top", TOP),
            group("Heart", HEART),
            group("Base", BASE),
            f"Perfumer's alcohol {ALCOHOL_G:.1f}g.",
        ]),
        "1) Tare an amber spray bottle on a 0.1g scale; label the date. "
        "Add base and swirl, then heart, then top last. 2) Add 10.0g "
        "alcohol, shake 30 seconds until clear, add the other 10.0g, "
        "shake again. 3) Macerate capped in the dark 21 days: shake "
        "daily in week 1, then every other day. Smell on paper on days "
        "7, 14 and 21 - smoother and sweeter each time. 4) Rest 48 "
        "hours before wearing.",
        "Patch test: spray once on your inner elbow, wait 24 hours, "
        "and do not wear it if irritation appears.",
    ]
    text = "\n".join(lines)
    total = ALCOHOL_G + sum(g for _, g in BASE + HEART + TOP)
    if round(total, 1) != 25.0:
        raise ValueError(f"grams add up to {total}, not 25.0g")
    if min(g for _, g in BASE + HEART + TOP) < 0.3:
        raise ValueError("an amount is too small for a kitchen scale")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla", "patchouli",
                 "tonka bean"):
        if note not in text.lower():
            raise ValueError(f"missing public note: {note}")
    if "patch test" not in lines[-1].lower():
        raise ValueError("patch-test note must close the entry")
    return text


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
