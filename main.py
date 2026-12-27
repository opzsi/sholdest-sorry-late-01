"""Write the late-reply excuse, answered in my head, to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry, I replied in my head so confidently that I spent the last "
    "three hours thinking you were the one who hadn't answered."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
