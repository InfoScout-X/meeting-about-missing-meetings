"""The Funniest Excuse for Missing a Meeting

Gate: /output/entry.txt, UTF-8, 1-150 characters;
task limit: one English sentence, at most 20 words.
Revised: the loop closes on "either", exactly twenty words.
"""

import os

ENTRY = (
    "Sorry, I was in a meeting about why I keep missing meetings, "
    "and nobody invited me to that one either."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 150
    assert len(ENTRY.split()) <= 20
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the funniest excuse for missing a meeting.
# The line is a small loop: the speaker missed the meeting
# because they were in a meeting, that meeting was about them
# missing meetings, and even that one reached them without an
# invitation. It is sayable to a boss in one breath, it admits
# the pattern instead of inventing traffic or a dead phone,
# and the final "either" lands the punchline by implying the
# original meeting was not the only one they were left out of.
# Exactly twenty words, one sentence, no preamble to trim.
