"""One Line, One Whole Story — entry program.

Writes a single line to /output/entry.txt. The line is a complete tiny
story: a named character makes one decisive, secret choice at a treaty
table, the war ends because of it, and the final words reveal that the
people who signed believe the peace was their own idea.
"""

import os

STORY = (
    "Interpreter Ana turned the general's insult into a compliment; "
    "both sides laughed, signed the treaty, and went home believing "
    "peace was their idea."
)


def main() -> None:
    assert 1 <= len(STORY) <= 240
    assert "\n" not in STORY
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STORY + "\n")


if __name__ == "__main__":
    main()
