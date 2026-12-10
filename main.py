from pathlib import Path

LINE = (
    "Your session has expired. Please log in again "
    "to continue from exactly where you didn't save."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
