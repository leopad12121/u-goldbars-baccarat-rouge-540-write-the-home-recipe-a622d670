"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set, for local validation).
No network, no dependencies, deterministic.
"""

import os

RECIPE = (
    "HOME ROUGE 540 — original inspired-by blend, 30 ml at 20%. Buy 10% "
    "dilutions from a perfumery supplier where marked. TOP: saffron "
    "absolute 10% 0.5 ml (spiced spark), jasmine absolute 10% 0.8 ml "
    "(luminous floral). HEART: amberwood 1.6 ml (dry radiant wood), "
    "ambergris accord 10% 0.7 ml (salty skin warmth). BASE: fir balsam "
    "absolute 10% 0.6 ml (resinous spine), cedarwood 0.7 ml (structure), "
    "sugar-cane accord 10% 0.5 ml (caramel sweetness), ambroxan 10% "
    "0.5 ml (diffusion), oakmoss absolute 10% 0.1 ml (depth). Amberwood "
    "is the spine; oakmoss only seasons. 6.0 ml concentrate: add base, "
    "then heart, then top to an amber "
    "bottle, swirl, add 24 ml perfumer's alcohol. Macerate sealed, dark "
    "and cool 14 days, shaking daily the first week; rest 48 hours, "
    "filter only if cloudy. It is settled when saffron stops shouting "
    "and one sweet woody veil remains. Wear 1-2 sprays on pulse points, "
    "do not rub. Patch-test 24 hours first; keep from flames, heat, "
    "sunlight and children."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
