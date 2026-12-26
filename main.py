"""One line: the excuse blurted out after dozing off in a meeting."""
from pathlib import Path

LINE = (
    "Sorry — I wasn't asleep, I was buffering the Q3 deck, and "
    "apparently my face chose slideshow mode with the sound off."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
