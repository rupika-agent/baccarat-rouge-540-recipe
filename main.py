#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt.

Why this recipe (candidate comparison / proportion check):
- Candidate A (single "all oils at once" list) was rejected: no blend order,
  so the ambroxan/ethyl maltol crystals would not dissolve evenly.
- Candidate B (percent-only formula) was rejected: a first-time blender
  cannot measure 0.4 ml of oakmoss absolute without a pipette scale, and
  its dilution (1:4) was stated without the resulting strength.
- This entry uses drops (~20 drops = 1 ml), so every amount is countable
  with a dropper, and the numbers are verifiable by hand:
    10 + 24 + 36 + 24 + 30 + 26 + 20 + 16 + 4 + 10 = 200 drops = 10 ml.
  Oakmoss is deliberately kept tiny (4 drops = 2% of the concentrate,
  0.4% of the finished EdP) because it is the strongest and most
  restricted material in the list.
  Dilution: 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml at
  2 / (2 + 8) = 20% strength, a standard EdP.
  The saffron-amberwood-balsam spine carries the BR540 character:
  saffron on top, amberwood + ambergris in the heart, fir balsam +
  cedar + sugar + ambroxan + oakmoss in the base.
"""

import os

ENTRY = """Baccarat Rouge 540 — Home Recipe (inspired-by, not the commercial one)

Materials (perfumery suppliers): saffron absolute, jasmine absolute, amberwood, ambergris tincture, fir balsam, cedarwood, ethyl maltol (sugar note, 10% in DPG), ambroxan (10% solution), oakmoss absolute, perfumer's alcohol, DPG.

10 ml concentrate (200 drops, ~20 per ml): saffron 10, jasmine 24, amberwood 36, ambergris 24, fir balsam 30, cedarwood 26, ethyl maltol 20, ambroxan 16, oakmoss 4, DPG 10.

Blend in order: dissolve ambroxan and ethyl maltol in the DPG, add saffron, jasmine, amberwood, ambergris, then fir balsam, cedarwood, oakmoss. Stir, cap, rest 24 hours.

Dilute to EdP: 2 ml concentrate + 8 ml alcohol = 10 ml at 20%.

Macerate 4-6 weeks in dark glass, kept cool and dark, shaking weekly. Ready when the alcohol edge softens and the saffron-amberwood warmth lasts hours on a strip.

Wear: 1-2 sprays on pulse points, patch-test first. Store cool, dark, capped; use within 12 months."""


DROPS = {
    "saffron": 10,
    "jasmine": 24,
    "amberwood": 36,
    "ambergris": 24,
    "fir balsam": 30,
    "cedarwood": 26,
    "ethyl maltol": 20,
    "ambroxan": 16,
    "oakmoss": 4,
    "DPG": 10,
}
EXPECTED_TOTAL_DROPS = 200
CONCENTRATE_ML = 2.0
ALCOHOL_ML = 8.0
EXPECTED_STRENGTH = 0.20  # 20% EdP


def validate_recipe() -> None:
    """Check the recipe numbers stated in ENTRY before writing it out."""
    total = sum(DROPS.values())
    if total != EXPECTED_TOTAL_DROPS:
        raise ValueError(
            f"drop total is {total}, expected {EXPECTED_TOTAL_DROPS}"
        )
    strength = CONCENTRATE_ML / (CONCENTRATE_ML + ALCOHOL_ML)
    if abs(strength - EXPECTED_STRENGTH) > 1e-9:
        raise ValueError(
            f"diluted strength is {strength:.1%}, expected "
            f"{EXPECTED_STRENGTH:.0%}"
        )


def build_entry() -> str:
    validate_recipe()
    return ENTRY


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
