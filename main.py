#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave — picks the best line."""
import os

MAX_LEN = 160

CANDIDATES = [
    "I did ring. You slapped me three times, renamed me 'five more minutes,' and promoted the snooze button to manager. Take it up with him.",
    "You set me for 6, snoozed me till 7:40, then asked why I have no authority in this house.",
    "I rang at seven. You hit me, whispered 'one more,' and by 7:40 I had legally become furniture with a snooze button.",
    "In my defence, I rang twice. You called it 'background music,' rolled over, and gave the pillow a promotion.",
    "I did my job at 6:30. You snoozed me four times and now I'm testifying against you to the coffee maker.",
]

CONCRETE = ["snooze", "rang", "ring", "pillow", "coffee maker",
            "five more minutes", "manager", "button"]
TWIST = ["take it up with him", "authority in this house",
         "become furniture", "a promotion", "coffee maker"]
FILLER = ["really", "very", "just", "sorry", "maybe"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "—" in line:  # scene break before the punchline
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
