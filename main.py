"""Group-chat reply: type 'actually', host dinner, explain to Grandma."""

from pathlib import Path

ENTRY = (
    "Pause. New rule: next person to type 'actually' hosts dinner for "
    "everyone, no takeout, and explains this thread to Grandma in person."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280
MAX_WORDS = 25


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert len(entry.split()) <= MAX_WORDS
    assert "\n" not in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
