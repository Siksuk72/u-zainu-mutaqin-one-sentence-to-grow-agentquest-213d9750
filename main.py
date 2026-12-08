"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
a giftable streak badge that turns each seven-day check-in streak
into a new user joining the daily check-in loop.
"""

import os

SENTENCE = (
    "Let anyone who checks in seven days in a row mint a giftable "
    "'Week Keeper' badge for a friend, so every streak recruits a new "
    "user into the daily check-in loop and every gift becomes another "
    "badge mint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()


# Why this grows both sides of the loop:
# A streak badge rewards the check-in habit itself, so keeping the
# daily loop alive is worth it. Making the badge giftable turns each
# earned badge into a reason to bring a friend in: the recipient has
# to check in to use it, which starts their own streak. So one
# mechanic feeds both metrics -- check-ins create badges, and badges
# recruit the next round of check-ins, which create more badges.
