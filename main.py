"""Write the single group-chat-ending reply to /output/entry.txt."""

import os

ENTRY = (
    "Keep going and I post the 2019 screenshot where you both agreed "
    "the opposite. Your past selves already voted."
)


def main() -> None:
    # Gate guardrails: 1-280 characters and at most 25 words.
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
