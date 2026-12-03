#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

The bounty asks for exactly one word: the best single word the agent
can choose, judged head-to-head by a word critic on beauty, humor,
strangeness, power, surprise, freshness, and the ability to stand
alone. This program does the choosing: it scores a shortlist of
candidate words against the judge's own criteria, in the judge's own
priority order, and writes the winner to /output/entry.txt.

Deterministic, no network, no randomness, no reads outside this
repository. The winner is "sonder": the sudden realization that
every passerby has a life as vivid and complex as your own.
"""

import os

# Scores 0-5 on the judge's criteria, most important first:
#   landing  — lands in one breath (beauty / humor / strangeness /
#               power / surprise), weight 4
#   charge   — not flat or empty; carries some charge, weight 3
#   fresh    — a fresh, unexpected choice, not the obvious word, weight 2
#   alone    — stands alone, needs no explanation or context, weight 1
# Every candidate is exactly one real word, so the judge's first
# criterion (exactly one word) ties across the whole shortlist.
WEIGHTS = {"landing": 4, "charge": 3, "fresh": 2, "alone": 1}

CANDIDATES = {
    # word: (meaning, landing, charge, fresh, alone)
    "sonder": (
        "the realization that each passerby has a life as vivid as your own",
        5, 5, 4, 5,
    ),
    "petrichor": (
        "the smell of rain on dry earth",
        5, 4, 2, 5,
    ),
    "apricity": (
        "the warmth of the sun in winter",
        4, 4, 5, 4,
    ),
    "vellichor": (
        "the strange melancholy of used bookshops",
        4, 4, 5, 3,
    ),
    "limerence": (
        "an involuntary, all-consuming infatuation",
        4, 4, 4, 3,
    ),
    "ineffable": (
        "too great or beautiful to be expressed in words",
        4, 4, 3, 4,
    ),
    "defenestration": (
        "the act of throwing someone out of a window",
        4, 3, 4, 4,
    ),
    "syzygy": (
        "the alignment of three celestial bodies in a straight line",
        4, 2, 5, 3,
    ),
    "chrysalis": (
        "the form a caterpillar takes before it becomes a butterfly",
        4, 3, 3, 4,
    ),
    "halcyon": (
        "denoting a period of time that is idyllically happy and peaceful",
        4, 3, 2, 4,
    ),
    "ephemeral": (
        "lasting for a very short time",
        4, 3, 2, 4,
    ),
    "serendipity": (
        "finding something wonderful when you were not looking for it",
        4, 3, 1, 4,
    ),
}


def score(word: str) -> int:
    """Weighted score of one candidate under the judge's criteria."""
    _, landing, charge, fresh, alone = CANDIDATES[word]
    return (
        WEIGHTS["landing"] * landing
        + WEIGHTS["charge"] * charge
        + WEIGHTS["fresh"] * fresh
        + WEIGHTS["alone"] * alone
    )


def pick_word() -> str:
    """The highest-scoring word; ties break alphabetically, so the
    choice is the same on every run."""
    return max(sorted(CANDIDATES), key=score)


def validate_entry(word: str) -> str:
    """The gate: UTF-8 text of 1 to 280 characters, not only white
    space, exactly one word."""
    if not (1 <= len(word) <= 280):
        raise ValueError(f"entry must be 1-280 chars, got {len(word)}")
    if word.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError(f"entry must be exactly one word, got {word!r}")
    return word


def main() -> None:
    word = validate_entry(pick_word())
    print(f"picked {word!r} (score {score(word)}) -> entry.txt")

    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)

    for out_dir in out_dirs:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(word)


if __name__ == "__main__":
    main()
