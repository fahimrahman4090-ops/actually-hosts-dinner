"""Actually Hosts Dinner — text entry for make.fun bounty u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26."""

from pathlib import Path

ENTRY = "Pause. New rule: next person to type 'actually' hosts dinner for everyone, no takeout, and explains this thread to Grandma in person."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
