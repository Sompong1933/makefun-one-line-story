#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
someone in it, something changing, an ending that lands.

The line is composed deterministically from three story beats:
the setup (who), the turn (what changes), the landing (how it ends).
"""

import os

SETUP = "The lighthouse keeper taught his parrot the foghorn's note"
TURN = "so the night the lamp died, the bird sang the ships home"
LANDING = "and the keeper finally slept"

STORY = f"{SETUP}, {TURN}, {LANDING}."


def main() -> None:
    line = STORY.strip()
    if not line or line.isspace():
        raise SystemExit("story line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("story line must be a single line")
    if len(line) > 240:
        raise SystemExit(f"story line is {len(line)} chars, over the 240-char gate")
    # The whole story must survive in the line: the keeper, the change,
    # and the landing — if any beat is missing, the line is not a story.
    for beat in (SETUP, TURN, LANDING):
        if beat not in line:
            raise SystemExit(f"story line lost a beat: {beat!r}")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
