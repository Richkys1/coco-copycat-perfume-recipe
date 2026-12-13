"""Citrus Rose, After Dark: an original inspired-by home perfume recipe.

The blend is built in equal thirds so a beginner can remember it:
10 drops of top notes, 10 of heart notes and 10 of base notes,
diluted to about 15% in alcohol for a 10 ml spray.
"""

from pathlib import Path

# Drops per ingredient, grouped by layer. Each layer sums to 10.
LAYERS = {
    "top": {"FCF bergamot": 5, "sweet orange": 5},
    "heart": {"rose": 4, "jasmine": 3, "lychee fragrance oil": 3},
    "base": {
        "white-musk fragrance oil": 4,
        "patchouli": 3,
        "vanilla": 2,
        "vetiver": 1,
    },
}

ALCOHOL_ML = 8.5
FRAGRANCE_ML = 1.5  # 30 drops at roughly 0.05 ml per drop

ENTRY = """Citrus Rose, After Dark - an original inspired-by blend, not the commercial formula.
Makes 10 ml: 8.5 ml perfumer's alcohol (or 190-proof vodka) + 30 drops fragrance (about 1.5 ml, 15%).
Top (10 drops): 5 FCF bergamot, 5 sweet orange.
Heart (10): 4 rose, 3 jasmine, 3 lychee fragrance oil.
Base (10): 4 white-musk fragrance oil, 3 patchouli, 2 vanilla, 1 vetiver.
Use cosmetic-grade oils. Add base, then heart, then top to the alcohol in a clean glass spray bottle; shake 30 seconds. Rest dark and cool 7-14 days, shaking daily, then test on a strip and adjust one drop at a time.
Safety: never exceed each supplier's IFRA leave-on limit; patch-test inside the elbow for 24 hours; keep from eyes, broken skin, flame and children. Label with the date.
"""


REQUIRED_NOTES = (
    "bergamot", "orange", "rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white-musk",
)
REQUIRED_SAFETY = ("IFRA", "patch-test", "cosmetic-grade", "flame")


def validate(entry: str) -> None:
    """Fail loudly if the recipe drifts from the gate or the formula."""
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # gate requires UTF-8 text
    total_drops = sum(sum(layer.values()) for layer in LAYERS.values())
    if total_drops != 30:
        raise ValueError(f"drops must sum to 30, got {total_drops}")
    if abs(ALCOHOL_ML + FRAGRANCE_ML - 10.0) > 1e-9:
        raise ValueError("alcohol + fragrance must make 10 ml")
    strength = FRAGRANCE_ML / (ALCOHOL_ML + FRAGRANCE_ML)
    if abs(strength - 0.15) > 1e-9:
        raise ValueError(f"fragrance strength must be 15%, got {strength:.1%}")
    lowered = entry.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    for term in REQUIRED_SAFETY:
        if term.lower() not in lowered:
            raise ValueError(f"missing safety term: {term}")
    if "not the commercial formula" not in lowered:
        raise ValueError("entry must state it is inspired-by, not a copy")


def output_path() -> Path:
    """Grader writes to /output; local runs fall back to ./output."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(exist_ok=True)
    return local_dir / "entry.txt"


def check_layers() -> dict:
    """Each layer is one third of the blend: exactly 10 drops."""
    totals = {name: sum(layer.values()) for name, layer in LAYERS.items()}
    for name, total in totals.items():
        if total != 10:
            raise ValueError(f"{name} layer must sum to 10 drops, got {total}")
    # The printed recipe must match the structured formula, drop for drop.
    for layer in LAYERS.values():
        for ingredient, drops in layer.items():
            if f"{drops} {ingredient}" not in ENTRY:
                raise ValueError(f"recipe text missing '{drops} {ingredient}'")
    return totals


def main() -> None:
    validate(ENTRY)
    totals = check_layers()
    path = output_path()
    path.write_text(ENTRY, encoding="utf-8")
    layers = ", ".join(f"{name}={total}" for name, total in totals.items())
    print(f"wrote {len(ENTRY)} characters to {path} (drops: {layers})")


if __name__ == "__main__":
    main()
