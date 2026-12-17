"""Actually Hosts Dinner — text entry for make.fun bounty.

Bounty: u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26
Task shape: the one reply that ends any group-chat argument, at most
25 words and 280 characters.  Instead of taking a side, the reply
changes the cost of continuing: the next person to type "actually"
hosts dinner for everyone — no takeout escape hatch — and must
explain the whole thread to Grandma in person, which makes winning
the argument suddenly far more expensive than dropping it.

Running this module writes ENTRY, byte for byte, to /output/entry.txt.
No network, no randomness, no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "Pause. New rule: next person to type 'actually' hosts dinner "
    "for everyone, no takeout, and explains this thread to Grandma "
    "in person."
)
MAX_CHARS = 280
MAX_WORDS = 25
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry:
        raise ValueError("entry must stay on one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; limit is {MAX_WORDS}")
    if "'actually'" not in entry:
        raise ValueError("entry must name the trigger word")


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    # Read back and compare, so a truncated or re-encoded output file
    # can never pass silently as the submitted entry.
    if output.read_text(encoding="utf-8") != entry:
        raise OSError(f"read-back mismatch for {output}")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
