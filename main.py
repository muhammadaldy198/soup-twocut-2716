"""Write the oversalted-soup rescue plan to /output/entry.txt.

Mechanism: two cuts, one test. First the pot itself is cut: a
measured litre of salty broth comes out and unsalted tomatoes and
boiling water go back in, so the soup in the pot is genuinely less
salty, not masked. Then each bowl carries a third unsalted
couscous under the soup, cutting the salt in every spoonful again
while the bowl still reads as soup. One test bowl locks the ratio
before guests are served, with a harsher and a blander branch
both measured in advance. The saved broth is frozen as salty
stock for grains, and nothing is thrown away.
"""

import os

PLAN = """1. Kettle on. Ladle 1 litre salty broth into a jug; keep it. Stir in 400g unsalted tinned tomatoes and 500ml boiling water; simmer 6 minutes.
2. Meanwhile, four bowls: 150g couscous, 100g frozen peas, 225ml boiling water over, cover 5 minutes. No couscous: torn bread or leftover rice.
3. Stir in 1 tablespoon lemon juice, 1 tablespoon olive oil. Test bowl: one-third couscous, soup over, taste. Harsh: half couscous. Bland: broth back 100ml at a time.
4. Serve at that ratio within 10 minutes, parsley on top. Freeze leftover broth as labelled salty stock for grains.
Why: the litre swap cuts the pot's salt; unsalted couscous cuts every spoonful again, leaving rich soup, not salt water.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLAN)


if __name__ == "__main__":
    main()
