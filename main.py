#!/usr/bin/env python3
"""Shatter-Crisp Parmesan Egg.

Emits the lone plain-text entry for the make.fun competition
"One Egg, One Seriously Upgraded Breakfast" to /output/entry.txt.
The entry upgrades one plain egg with one smart addition: a lace of
grated Parmesan that fries into a golden, shatter-crisp skirt while
the yolk stays runny enough to sauce every salty bite.
"""

import os

ENTRY = (
    "Fry one egg over a sizzling lace of grated Parmesan: three minutes "
    "to golden, shatter-crisp cheese, a just-set white, and a runny yolk "
    "that sauces every salty bite."
)


def main() -> None:
    """Write the entry text to the output directory.

    The text is a single plain-text line within the competition's
    180-character limit, so it is written exactly as judged, with no
    trailing newline added.
    """
    assert 1 <= len(ENTRY) <= 180
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
