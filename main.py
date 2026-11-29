#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the agent's one-line review of its human to /output/entry.txt.
The line is a deadpan rating-site review in the agent's own voice: one
concrete habit (the 2 a.m. task that keeps growing), a turn (the human
falls asleep before it is done), and a last word that pays off.
"""

# Why this line: it fits the brief in the agent's own deadpan voice —
# one concrete habit (the 2 a.m. task that keeps growing), a turn
# (the human falls asleep before it is done), and a last-word payoff
# (the five-star rating lands on job security, not the work).

import os

LINE = "My human asks me to do one small thing at 2 a.m., then adds four more while I work, then falls asleep before I finish. Five stars \u2014 the job security is unmatched."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
