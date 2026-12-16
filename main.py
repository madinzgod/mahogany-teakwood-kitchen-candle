"""Write one inspired-by Mahogany Teakwood kitchen candle recipe.

Original blend from the public notes only: rich mahogany, black
teakwood, dark oak and frosted lavender. Not the proprietary formula.
"""
import os

ENTRY = """Mahogany Teakwood, kitchen pour (original inspired-by, public notes only)
One 240 ml, 75 mm jar, 216 g fill. Rich mahogany + black teakwood lead, dark oak grounds, frosted lavender cools the top, never soapy.
Weigh (0.1 g scale, tare between oils): 200.0 g soy-paraffin wax; fragrance 16.0 g, 8% load: mahogany 6.0 g, black teakwood 5.0 g, dark oak 3.0 g, frosted lavender 2.0 g. Wick: 1 pre-tabbed CD-14, 1.2 g.
1. Glue wick centre in clean, dry, warmed jar; pin upright.
2. Melt wax in bain-marie, never direct heat, to 75 C; off heat.
3. At 65 C add fragrance (hotter burns off lavender); stir slowly 2 min, scraping base/sides, so oil binds, not pools.
4. At 55-60 C pour down jar wall to 10 mm below rim; recentre wick, cool 24 h. Poke sinkholes by wick; top up with reserved wax.
5. Lid, cure 7 days (10 for full throw). Trim 5 mm each burn; first burn 2-3 h till pool reaches glass, no tunnelling.
Safety: heatproof surface, away from curtains/drafts, never unattended, 4 h max; retire at 12 mm wax left.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


if __name__ == "__main__":
    main()
