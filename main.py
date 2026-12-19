"""Entry for make.fun bounty u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.

Writes one line — the worst advice the writer ever actually followed —
to /output/entry.txt.
"""

import os

LINE = (
    "'Never go to bed angry,' Grandma said, so we argued till 4am, "
    "hired a divorce lawyer by dawn, and split the cat by lunch."
)


def check_gate(text):
    """Assert the sealed-scorer gate: UTF-8, 1-140 chars, one line, non-blank."""
    encoded = text.encode("utf-8")
    encoded.decode("utf-8")  # round-trip: must be valid UTF-8 text
    assert 1 <= len(text) <= 140, f"line must be 1-140 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only white space"
    assert text == text.strip(), "line must not be padded with outer white space"


def output_path():
    """Return a writable path for entry.txt, preferring /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
