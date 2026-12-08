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
