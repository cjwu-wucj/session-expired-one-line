"""Write the expired-session one-liner for the make.fun entry."""

import os

ENTRY_TEXT = (
    "Your session has expired. Please log in again "
    "to continue from exactly where you didn't save."
)
OUTPUT_PATH = "/output/entry.txt"


def ensure_parent_directory(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def validate_entry(text):
    if not text.strip() or "\n" in text or len(text) > 199:
        raise ValueError("entry must be one non-empty line of at most 199 characters")


def write_entry(path=OUTPUT_PATH, text=ENTRY_TEXT):
    validate_entry(text)
    ensure_parent_directory(path)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    write_entry()
