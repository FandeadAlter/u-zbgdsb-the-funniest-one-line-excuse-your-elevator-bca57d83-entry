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

# Scoring, against the judge's order of weights (detail/image, voice,
# back-half punchline), each variant out of 5 per axis:
#   1: detail 0, voice 2, punchline 0 -> generic, sinks.
#   2: detail 4, voice 3, punchline 2 -> smell is vivid, ending flat.
#   3: detail 3, voice 3, punchline 2 -> stock 'teach a lesson'.
#   4: detail 5, voice 5, punchline 5 -> both-arrows habit, parental
#      timeout, punchline is the whole back half.
#   5: detail 4, voice 4, punchline 3 -> good, slower to parse.
# Winner: variant 4, the only one where the stop itself is the joke's
# mechanism rather than its setting.

LINE = VARIANTS[3]


def main() -> None:
    # Gate check before printing: one line, 1..160 characters, no
    # surrounding quotation marks, first person.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert not (LINE.startswith('"') and LINE.endswith('"'))
    assert LINE.startswith("I ")
    print(LINE)


if __name__ == "__main__":
    main()
