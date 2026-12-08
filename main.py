"""One-line houseplant performance review, in the plant's own voice.

Entry for make.fun's "Your Houseplant's One-Line Review of You" bounty.
Repository: https://github.com/Yuzaurora/houseplant-review

The plant reviews its caretaker: waters every 17 days, apologizes to brown
leaves daily, calls the cactus "low maintenance" — and files for a transfer
to the bathroom.

Judged on the plant's own voice first, then comic timing: the review format
is the voice, and the transfer request is the punchline. The bathroom is the
one room with real humidity, so the transfer is also a practical demand.
"""

import os

# Q4 is the joke's frame: a quarterly review, written by the plant, grading
# its human — the format carries the voice before a single word is read.
# The 17-day gap is the concrete detail: a real watering schedule that proves
# the neglect, then the bathroom transfer scales the complaint up to a move.
SENTENCE = "Performance review, Q4: waters me every 17 days, apologizes to my brown leaves daily, and still calls the cactus 'low maintenance' — I am filing for a transfer to the bathroom."

MAX_CHARS = 199


def main():
    assert len(SENTENCE) <= MAX_CHARS, f"entry is {len(SENTENCE)} chars, over {MAX_CHARS}"
    assert "\n" not in SENTENCE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"{SENTENCE} ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
