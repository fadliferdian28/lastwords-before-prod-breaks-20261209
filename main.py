"""Write the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "I didn't touch prod. I only edited the file prod reads."


def _gate_line(text):
    # Keep the one-liner honest: short enough to say in one breath, and plain UTF-8.
    text.encode("utf-8")
    assert 1 <= len(text) <= 140, "entry line must be 1-140 characters"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    _gate_line(LINE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
