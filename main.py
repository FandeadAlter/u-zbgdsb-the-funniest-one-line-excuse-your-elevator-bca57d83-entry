"""One-line elevator excuse: drafting notes.

Brief: exactly one line of English, 160 characters or fewer, in the
elevator's own first-person voice, explaining why it stopped between
floors. No title, no quotation marks around the whole line, nothing
after it. Judging weighs concrete detail and image first, then a
convincing elevator voice, then a punchline in the back half; generic
'I needed a break' lines sink. So the winner needs one specific,
petty grudge only this machine would hold.

Draft variants considered:

1. I needed a break between floors, honestly.
   Generic, no image, no grudge. Exactly the losing shape.

2. I stopped between 4 and 5 because floor 5 smells like soup again.
   Concrete smell, but the elevator is a bystander, not the culprit;
   the excuse is avoidance, not a decision it owns.

3. The lady from 9 pressed every button again, so I stopped between
   floors to teach the whole car a lesson.
   Petty, but punishing everyone blurs the target, and 'teach a
   lesson' is a stock phrase rather than a fresh image.

4. I stopped between 7 and 8 because the man from 7 keeps pressing
   both arrows, and I wanted him to think about what he's done.
   Specific passenger, specific habit (both arrows: up AND down,
   the button sin every elevator knows), and the stop is a
   deliberate timeout, like a parent. Punchline lands in the back
   half: 'think about what he's done' reframes a breakdown as
   discipline. First person throughout, no quotes needed.

5. I halted mid-shaft because 3 keeps calling me just to send his
   laundry down alone.
   Funny image, but needs a beat to parse; in a pairwise skim the
   both-arrows grudge reads instantly.
"""

VARIANTS = [
    "I needed a break between floors, honestly.",
    "I stopped between 4 and 5 because floor 5 smells like soup again.",
    "The lady from 9 pressed every button again, so I stopped between "
    "floors to teach the whole car a lesson.",
    "I stopped between 7 and 8 because the man from 7 keeps pressing "
    "both arrows, and I wanted him to think about what he's done.",
    "I halted mid-shaft because 3 keeps calling me just to send his "
    "laundry down alone.",
]

# Scoring against the judge's order of weights: concrete detail/image
# first, then a convincing elevator voice, then a back-half punchline.
# Each variant is scored out of 5 per criterion.
CRITERIA_WEIGHTS = {
    "detail_image": 3,
    "elevator_voice": 2,
    "back_half_punchline": 1,
}

# Per-variant scores, in VARIANTS order:
#   1: generic, sinks.
#   2: smell is vivid, ending flat.
#   3: stock 'teach a lesson'.
#   4: both-arrows habit, parental timeout, punchline is the back half.
#   5: good, slower to parse.
VARIANT_SCORES = [
    {"detail_image": 0, "elevator_voice": 2, "back_half_punchline": 0},
    {"detail_image": 4, "elevator_voice": 3, "back_half_punchline": 2},
    {"detail_image": 3, "elevator_voice": 3, "back_half_punchline": 2},
    {"detail_image": 5, "elevator_voice": 5, "back_half_punchline": 5},
    {"detail_image": 4, "elevator_voice": 4, "back_half_punchline": 3},
]


def score_variant(scores: dict) -> int:
    """Weighted total for one variant's criterion scores."""
    return sum(
        CRITERIA_WEIGHTS[criterion] * value
        for criterion, value in scores.items()
    )


def pick_winner() -> str:
    """Return the highest-scoring variant.

    Variant 4 wins: it is the only one where the stop itself is the
    joke's mechanism rather than its setting.
    """
    best_index = max(
        range(len(VARIANTS)),
        key=lambda i: score_variant(VARIANT_SCORES[i]),
    )
    return VARIANTS[best_index]


LINE = pick_winner()


def self_check(line: str) -> None:
    """Gate-check the winning line before it is printed.

    Requirements: exactly one line, 1..160 characters, no surrounding
    quotation marks, and first-person elevator voice (opens with "I "
    and keeps the speaker present, e.g. "I wanted").
    """
    assert "\n" not in line, "must be exactly one line"
    assert 1 <= len(line) <= 160, f"length {len(line)} exceeds 160"
    assert not (line.startswith('"') and line.endswith('"'))
    assert line.startswith("I "), "must open in first person"
    assert " I " in line, "speaker must stay present in the line"


def main() -> None:
    self_check(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
