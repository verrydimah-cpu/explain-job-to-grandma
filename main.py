"""Explain Your Job to Grandma in One Line.

Mechanic: the program writes one sentence (at most 25 words, at most 200
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
The sentence explains a modern job -- content moderator -- by translating it
into a role every grandmother already knows: the church usher. She smiles,
finds everyone a seat, and quietly escorts out anyone shouting during the
sermon, which is exactly what a moderator does to rude posts online.

Tournament summary: 18 candidates were drafted across eight modern jobs
(prompt engineer, data analyst, cloud engineer, content moderator, UX
researcher, DevOps, social media manager, AI trainer) and several grandma
worlds (kitchen, church, garden, neighbors, recipes, gossip). Pairwise
elimination judged clarity for grandma first, then the laugh, relatability,
and originality. Prompt-engineer lines ("asking twice, slower") were funny
but hid the job; data-analyst jam counting was clear but wordy; the cloud
attic was relatable but flat. The church-usher moderator line won the final
because the job clicks instantly, the image is warm and specific, and the
punchline -- escorting out the shouter -- lands on one read.
"""

import os

LINE = (
    "I'm the church usher of the internet, Grandma: I smile, find everyone "
    "a seat, and quietly escort out anyone shouting during the sermon."
)


def main() -> None:
    # Gate guards: one sentence, at most 25 words and 200 characters.
    assert len(LINE.split()) <= 25, "line exceeds 25 words"
    assert 1 <= len(LINE) <= 200, "line exceeds 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
