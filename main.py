"""Two Drops Left: one passive-aggressive coffee machine note.

The joke is dressed as an office audit. Calling the culprit a
"two-drop donor" keeps the surface impeccably polite, while the
bureaucratic triad -- noted, measured, and found -- builds to the
final sting: the donation was exactly two drops short of helping.
That arithmetic makes the two drops themselves the detail that cuts,
and the whole line is easy to picture taped above the pot.
"""

import os

NOTE = (
    "Dear two-drop donor, your generosity has been noted, measured, "
    "and found exactly two drops short of helping."
)


def main() -> None:
    """Write the single-line note to the harness output path."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    # Gate guard: one non-empty line, at most 180 characters.
    assert 1 <= len(NOTE) <= 180
    assert "\n" not in NOTE
    main()
