"""Write one inspired-by Mahogany Teakwood kitchen candle recipe.

Original blend from the public notes only: rich mahogany, black
teakwood, dark oak and frosted lavender. Not the proprietary formula.
"""
import os

ENTRY = """Mahogany Teakwood - Kitchen Version (original, inspired-by only)
One 240 ml jar, about 216 g. Public notes: rich mahogany and black teakwood lead, dark oak grounds them, frosted lavender cools the top.
Weigh (0.1 g scale, tare between oils): 200.0 g soy-paraffin wax; fragrance 16.0 g (8%): mahogany 6.0 g, black teakwood 5.0 g, dark oak 3.0 g, frosted lavender 2.0 g. Wick: 1 pre-tabbed cotton CD-14 (1.2 g), 75 mm jar.
1. Stick wick dead centre in clean, dry, warmed jar; pin upright with a clothespin.
2. Melt wax in a bain-marie (never direct heat) to 75 C; off heat.
3. At 65 C add fragrance; stir slowly 2 min, scraping sides, so oils bind, not pool.
4. At 55-60 C pour slowly down jar wall to just below rim; recentre wick, leave 24 h. Poke any sinkhole by wick; top up with leftover wax.
5. Lid, cure 7 days. Trim wick to 5 mm each burn; first burn 2-3 h, till pool reaches glass.
Safety: heatproof surface, away from curtains/drafts, never unattended, 4 h max; retire at 12 mm wax left.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


if __name__ == "__main__":
    main()
