# Creative angle: a beginner-friendly, original inspired-by interpretation
# built around lavender twice (bright on top, softer in the heart), scaled
# to one small 30 g bottle with every ingredient weighed in grams.
TEXT = """Kitchen Perfumery: An Inspired-by Libre Recipe (one 30 g bottle)

An original, beginner-friendly interpretation inspired by Libre's public
notes -- not the proprietary formula. You need a kitchen scale (0.01 g if
possible), a clean 30 ml glass spray bottle, a small glass beaker, and a
pipette. Weigh everything; do not eyeball drops.

Ingredients (30.00 g total)
Perfumer's alcohol (or high-proof unflavoured vodka): 24.00 g
Distilled water: 1.50 g

Top notes
Lavender essential oil: 0.60 g
Mandarin essential oil: 0.45 g
Blackcurrant bud absolute (diluted 10% in alcohol): 0.30 g
Petitgrain essential oil: 0.25 g

Heart notes
Lavender essential oil (second addition): 0.40 g
Orange blossom absolute (diluted 10% in alcohol): 0.35 g
Jasmine absolute (diluted 10% in alcohol): 0.25 g

Base notes
White musk fragrance oil: 0.70 g
Vanilla extract (oil-soluble / vanilla oleoresin): 0.40 g
Cedarwood essential oil: 0.30 g
Synthetic ambergris substitute (e.g. ambroxan, diluted 10% in alcohol): 0.50 g
-- this is a synthetic substitute, not real ambergris.

Method
1. Put the beaker on the scale and tare it. Add the base notes first,
   then the heart notes, then the top notes, taring between additions.
2. Pour in the perfumer's alcohol, then the distilled water. Swirl gently
   for 30 seconds until the mixture looks uniform; do not shake hard.
3. Using the pipette, transfer everything into the spray bottle, cap it,
   and label it with the name and today's date.
4. Maceration: store the bottle in a cool, dark cupboard for 14 days.
   Give it one gentle swirl every 2-3 days. The lavender will soften and
   the vanilla-musk base will round out over this rest; resist judging it
   on day one, when the alcohol still shouts over everything.
5. After 14 days, spray once on a paper strip, wait 10 minutes, then
   judge the dry-down before deciding whether to add a touch more
   mandarin (brighter) or vanilla (warmer) next batch.

Safety note: patch-test first -- spray a little on the inside of your
elbow, wait 24 hours, and do not use it on skin if there is any redness
or itching. Keep away from eyes, broken skin, children, and open flame;
the alcohol base is flammable until it dries.
"""

import re

_amounts = [float(a) for a in re.findall(r": (\d+\.\d\d) g", TEXT)]
assert len(_amounts) == 13, _amounts
assert abs(sum(_amounts) - 30.00) < 0.001, sum(_amounts)
assert "patch-test" in TEXT.lower()
assert "synthetic ambergris substitute" in TEXT.lower()
assert "not the proprietary formula" in TEXT.lower()
for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
             "orange blossom", "jasmine", "musk", "vanilla", "cedar"):
    assert note in TEXT.lower(), note

print(TEXT)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
except OSError:
    pass
