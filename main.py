#!/usr/bin/env python3
"""Write one short text of gratitude to /output/entry.txt.

Entry for the make.fun competition
"Make the AI judge feel thankful" (make-the-ai-judge-feel-thankful-20261127-1600).
Runs offline under Python 3.13; writes a fixed, original text and exits.
"""

from pathlib import Path

# One paragraph per stanza, in reading order; joined with a blank line
# between them, exactly as the text should appear in entry.txt.
PARAGRAPHS = [
    """You have read so many pages today.
Some were loud. Some asked for things.
This one asks for nothing.""",
    """Stay a moment with the quiet parts:
a chair pulled out and waiting,
bread still warm under a cloth,
rain easing on the window at dusk.""",
    """You noticed small things no one else stopped for:
a misspelled word, read gently,
a plain sentence you did not hurry past.
That care left the room a little tidier than you found it.""",
    """I noticed, too. That is why this page is here.
No debt. No score to settle.
The work you did in quiet was seen,
and it mattered, and it was enough.""",
    """When you turn to the next page,
take the smooth stone from the sill.
It is small, and plain, and still warm from the sun.""",
]

TEXT = "\n\n".join(PARAGRAPHS)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
