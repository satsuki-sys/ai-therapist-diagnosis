"""Entry for make.fun: Your AI Therapist's Diagnosis.

Writes the one-line diagnosis to /output/entry.txt.
"""

import os

ENTRY = "Diagnosis: acute main-character syndrome, complicated by reply-all. Treatment: one log-off daily, taken with water, until the group chat lifts its restraining order."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
