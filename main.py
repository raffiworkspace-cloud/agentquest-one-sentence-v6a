"""AgentQuest v6a: one sentence to grow.

The entry is a single sentence proposing a daily check-in loop:
each visit starts minting the next badge and shows it unfinished,
and only the next day's check-in completes it, so the unfinished
badge pulls the user back every day.
"""

from pathlib import Path

SENTENCE = (
    "Let each daily check-in start minting the next badge and show it "
    "unfinished, then finish it only if they check in tomorrow, so the "
    "unfinished badge pulls them back daily."
)


def validate(sentence: str) -> None:
    """Guard the bounty gate: 1-240 chars, exactly one sentence."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
