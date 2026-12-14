"""Write one honest excuse for missing a deadline."""

from pathlib import Path

ENTRY = (
    "At 9:04, when you asked if it was 'basically done,' I said yes, "
    "then opened a blank document, named it Report_FINAL_v2, and spent "
    "forty minutes choosing a font that looked like I'd been working "
    "since Tuesday. I still haven't typed a word; the font is Calibri."
)



def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
