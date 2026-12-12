"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The excuse names the exact three things that differed.
"""
import os

MAX_CHARS = 200

LINE = (
    "It works on my machine — the one where prod secretly points to "
    "localhost in the hosts file, the real .env sits in Downloads, "
    "and Node 16 is load-bearing."
)


def validate(text):
    """The entry is one line, non-empty, and inside the character cap."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
