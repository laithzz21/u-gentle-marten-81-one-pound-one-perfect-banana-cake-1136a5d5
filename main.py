#!/usr/bin/env python3
"""Write the banana cake entry to the make.fun output path."""
import os
from pathlib import Path

ENTRY = """One-Pound Banana Cake
Flour 1 lb (454g); soft butter 1 lb (454g); sugar 1 lb (454g); beaten eggs 1 lb (454g, ~8); very ripe bananas 1 lb (454g peeled, black). +2tsp baking powder, 1tsp salt, 2tsp vanilla, 1tsp cinnamon.
1. Heat oven 170°C/340°F; line 23cm/9in deep round tin.
2. Beat butter+sugar 3-4 min till pale/fluffy. Beat in eggs slowly; add 1tbsp flour if curdling.
3. Mash bananas chunky; stir in with vanilla. Fold in flour, baking powder, salt, cinnamon till no dry streaks.
4. Scrape into tin, level; bake 65-75 min till deep golden, springy, skewer bearing moist crumbs not wet batter. Cool 15 min in tin, then rack: tender buttery crumb, caramelised edges, warm banana perfume.
Variations: A) Fold in 100g toasted walnuts; cardamom, not cinnamon. B) Marble 1/3 batter with 3tbsp cocoa, swirl once.
Tips: Moist crumb: stop at moist crumbs, not a dry skewer. Even rise: room-temp butter/eggs, level top, don't peek 45 min. Banana flavour: black fragrant fruit; pale ones taste starchy.
"""


def validate(text: str) -> None:
    """Fail loudly if the entry would miss the 1-1000 character gate."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, outside 1-1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    required = (
        "Flour 1 lb (454g)", "butter 1 lb (454g)", "sugar 1 lb (454g)",
        "eggs 1 lb (454g", "bananas 1 lb (454g", "170°C/340°F",
        "65-75 min", "Variations:", "Tips:", "Moist crumb",
        "Even rise", "Banana flavour",
    )
    missing = [item for item in required if item not in text]
    if missing:
        raise ValueError(f"entry is missing required elements: {missing}")


def output_path() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    # Read back and re-validate what actually landed on disk, so a
    # truncated or corrupted write can never pass silently.
    written = path.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("written entry differs from the authored entry")


if __name__ == "__main__":
    main()
