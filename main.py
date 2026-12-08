#!/usr/bin/env python3
"""Entry for 'One Sentence to Grow AgentQuest' (make.fun).

Writes a single growth idea — one sentence — to /output/entry.txt.
Deterministic: the same sentence is written on every run.
Standard library only, no network access.
"""

import os

# Revised draft: tiered weekly streak badges.
# Stronger than the single 7-day badge because it drives BOTH metrics on
# every tier: protecting the streak brings users back for daily check-ins,
# and each unlocked week mints a new badge that shows on their profile.
# Concrete mechanism (streak tiers on the existing badge/check-in flow),
# clear causal chain, works with profiles, badges and check-ins.
SENTENCE = (
    "Add weekly streak badges that unlock only through consecutive daily "
    "check-ins and appear on the user's profile, so protecting the streak "
    "drives daily check-ins and each unlocked tier mints a new badge."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
