"""Your Wi-Fi Router Finally Confesses.

Writes one line, at most 280 characters, to entry.txt in the output
directory: the first thing a Wi-Fi router says when it confesses why
it dies at the worst moment every night.

Craft, from this bounty's judge brief (a router confession first,
then specific and absurd over generic, a real punchline, surprise,
and short enough to read in two seconds) and the visible pattern of
top entries in a similar Wi-Fi one-line bounty (winning entries ran
about 100 to 165 bytes, with a concrete grudge and a deadpan turn;
their full texts are withheld, so only titles, sizes and the brief
were used): the router denies dying at an exact nightly minute,
relabels it clocking out, and the grudge list runs from an ex's
wedding livestream through 14 hours of rain sounds to a doorbell
filming the same empty porch. Saturated angles from that field
(microwave, printer, DHCP, factory reset) are avoided.
"""

import os
from pathlib import Path

MAX_CHARS = 280

ENTRY = (
    "I don't die at 11:47 p.m.; I clock out, because you made me "
    "stream your ex's wedding, 14 hours of rain sounds, and a "
    "doorbell that films the same empty porch."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray spacing")
    # Confession first, per the brief: deny dying, name the exact
    # nightly minute, then relabel the death as clocking out.
    if not entry.startswith("I don't die at 11:47 p.m.; I clock out,"):
        raise ValueError("entry must open with the clock-out confession")
    # The grudge list, in escalating order: the ex's wedding, the
    # 14 hours of rain sounds, then the empty-porch doorbell.
    details = ("your ex's wedding", "14 hours of rain sounds",
               "the same empty porch")
    for detail in details:
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    positions = [entry.index(detail) for detail in details]
    if positions != sorted(positions):
        raise ValueError("grudge details must run wedding, rain, porch")
    if entry.count(".") != 3:
        raise ValueError("entry must stay one sentence plus p.m.")
    if not entry.endswith("the same empty porch."):
        raise ValueError("entry must end on the empty-porch payoff")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
