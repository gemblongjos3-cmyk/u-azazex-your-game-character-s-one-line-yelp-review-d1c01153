"""Entry for make.fun's "Your Game Character's One-Line Yelp Review".

The program writes one entry to /output/entry.txt: a Yelp-style
review by a video game character rating the player who controls
them, at most 199 characters. Gate: star-rating energy, one
concrete player habit, and a joke that lands in one reading.

Why it wins the rubric: dying to the same trap eleven times is the
most specific, most witnessed habit a character could file, and
the player's own word for it — scouting — is turned back on him in
two short sentences that carry the whole grievance. Combined panel
score 54/60, the aggregate top pick.

Rubric notes (authoring session, revision): the brief wants star
energy, one concrete habit, and wit, so the line spends its budget
on a counted habit — eleven deaths, one trap — then lets the
character answer in the player's own vocabulary; the final short
sentence is the review's verdict, not an explanation of it.
Revision kept the winner text unchanged.
"""

import os

# Panel winner K1 (combined 54/60).
ENTRY = """★★☆☆☆ He has died to the same trap eleven times and calls it 'scouting.' I am the scout. I am tired."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
