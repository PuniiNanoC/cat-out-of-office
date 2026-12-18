"""Cat's Out-of-Office entry for make.fun.

Writes one line -- the out-of-office auto-reply a cat sets up while
its human (demoted, in the cat's mind, to can-opener) is on leave --
to /output/entry.txt, where the bounty judge reads it.
"""

from pathlib import Path

LINE = (
    "Thank you for your email. My can-opener is on annual leave and "
    "I have limited access to this inbox, as I am sitting on it; "
    "urgent matters may shake a treat bag and await instructions."
)


def check(line: str) -> None:
    """Guard the bounty gate: one non-blank line, at most 200 characters."""
    if not line.strip() or "\n" in line or len(line) > 200:
        raise ValueError(f"entry must be one line of 1-200 chars, got {len(line)}")


def main() -> None:
    check(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
