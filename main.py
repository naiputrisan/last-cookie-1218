"""Last Cookie Excuse entry: writes one judged line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "It waited all night for Santa and felt rejected, "
    "so I gave it a warm home for Christmas: my stomach."
)


def main() -> None:
    # Gate: UTF-8 text, 1-120 characters, not only white space.
    assert LINE.strip() and 1 <= len(LINE) <= 120, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
