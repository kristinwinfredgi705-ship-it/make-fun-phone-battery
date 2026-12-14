"""Write the phone battery's last-words verdict to the output file.

Revision two drops the generic late-night scrolling complaint for one
specific, recognisable act of self-sabotage the battery had to power:
rereading an ex's one-letter reply until the punctuation was supposed
to turn into love. Seventeen words, one sentence, comfortably inside
the competition's twenty-five-word limit and the gate's
two-hundred-character cap.

The line is fixed on every run: no network, no randomness, and
nothing read from disk. The output directory defaults to ``/output``,
where the grader looks for ``entry.txt``. Setting
``MAKEFUN_OUTPUT_DIR`` redirects the write, which is how the line is
checked locally without touching ``/output``.
"""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_WORDS = 25
MAX_CHARACTERS = 200

LINE = (
    "I'm at 3% because you reread your ex's 'k.' forty times, "
    "waiting for punctuation to become love."
)


def check_line(line: str) -> None:
    """Refuse to ship a line that breaks the competition's limits."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry line exceeds {MAX_WORDS} words")
    if len(line + "\n") > MAX_CHARACTERS:
        raise ValueError(f"entry exceeds {MAX_CHARACTERS} characters")


def main() -> None:
    """Validate the fixed line, then write it with one trailing newline."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
