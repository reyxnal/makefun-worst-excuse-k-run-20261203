"""Entry program for make.fun's worst-excuse bounty.

Writes one funny one-line excuse to /output/entry.txt. The sealed
gate requires UTF-8 text of 1 to 280 characters on a single line, so
the excuse is checked before it is written and the program fails
loudly instead of emitting an invalid entry.
"""

import os
import sys

SETUP = (
    "My thumbs staged a walkout after paragraph two and left tiny "
    "picket signs on the keyboard"
)
PUNCHLINE = "so 'k' was the only letter that crossed the line."
EXCUSE = f"{SETUP}, {PUNCHLINE}"


def validate(text: str) -> str | None:
    """Return an error message when text breaks the sealed gate."""
    if not 1 <= len(text) <= 280:
        return f"excuse length {len(text)} outside 1..280"
    if "\n" in text or not text.strip():
        return "excuse must be one non-empty line"
    return None


def main() -> int:
    problem = validate(EXCUSE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
