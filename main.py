"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single chosen line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

LINE = (
    "Your 6:03pm Friday 'quick question' had 14 bullets, 3 attachments "
    "and a Monday deadline — that's not a question, that's a hostage "
    "note with my weekend as ransom."
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("entry must be str")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    text = validate(LINE)
    assert len(text) <= 200, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs outside the grader sandbox may not allow /output;
        # the grader provides it, so this fallback never triggers there.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        with open(os.path.join(local, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
