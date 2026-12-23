"""
Santal 33 at the Kitchen Table - entry generator.

Proportion strategies sketched in-session:
A) 12% light cologne (88g alcohol / 12g scent): gentle and cheap, but the
   sandalwood-iris-leather core reads thin and fades fast.
B) 20% eau de parfum (80g alcohol / 20g scent): sandalwood clearly leads,
   iris and leather stay present, cardamom/violet only season it. Best
   match for criteria 1-2 while still simple for a first-timer.
C) 30% extrait (70g carrier / 30g scent): longest wear, but costly,
   harsher on skin, and cardamom/leather easily take over.

Comparison: B wins on note balance, beginner safety, and cost. A is too
weak to read as Santal 33; C risks an overpowering, irritating blend.

Revision of B: nudged sandalwood up (7.0 -> 7.4g) and trimmed leather
(1.8 -> 1.7g) and cardamom (1.2 -> 1.1g), giving cedar/ambrox 2.4g each
for dry woody lift; fragrance total stays 20.0g, batch stays 100.0g.
"""

import os
import sys

RECIPE = """Santal 33 at the Kitchen Table (100g batch)

You need: 0.1g scale, clean amber bottle, cosmetic-grade oils/accords.
- Perfumer's alcohol: 80.0g
- Sandalwood oil: 7.4g
- Cedarwood oil: 2.4g
- Ambrox solution: 2.4g
- Iris accord: 2.1g
- Papyrus accord: 1.9g
- Leather accord: 1.7g
- Cardamom oil: 1.1g
- Violet accord: 1.0g
Total: 100.0g

Mix:
1. Weigh the alcohol into the bottle.
2. Stir in the ambrox until dissolved, then add sandalwood, cedarwood, papyrus, leather, iris and violet, stirring after each.
3. Add cardamom last. Cap and shake gently for 30 seconds.
4. Curing time: macerate 14 days (2 weeks) in a cool, dark cupboard; shake daily in week one.
5. Rest 2 days, coffee-filter if cloudy, then decant into a spray bottle.

Safety: patch-test first: dab a little on your inner elbow, wait 24 hours before wider use, and stop if it itches or reddens. Keep off eyes/broken skin, away from children and flames.
"""


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
