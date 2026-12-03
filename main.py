"""Entry program for make.fun's worst-excuse bounty.

Writes one funny one-line excuse to /output/entry.txt. The sealed
gate requires UTF-8 text of 1 to 280 characters on a single line, so
the excuse is checked before it is written and the program fails
loudly instead of emitting an invalid entry.
"""

import os
import sys

SETUP = "Paragraph two made me put my phone face-down like a live grenade"
PUNCHLINE = "when I picked it back up, 'k' had already escaped."
EXCUSE = f"{SETUP}; {PUNCHLINE}"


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
