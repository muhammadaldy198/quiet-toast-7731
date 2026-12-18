"""Write the vanilla coffee room scent recipe to the entry file.

Not another simmer pot: a toasted jar diffuser with
no heat and no flame. Toasting wakes the coffee oils,
salt holds the scent and releases it slowly, and the
split vanilla pod keeps feeding warmth for two weeks.
Exact grams throughout, kitchen ingredients only,
room scent only, never anything meant for skin.
"""

import os

RECIPE = (
    "Toasted Vanilla-Coffee Jar Diffuser (no heat, lasts 2 weeks)\n"
    "Grams: 40g whole coffee beans, 1 split vanilla pod (3g), "
    "5g cacao nibs, 2g cinnamon bark, 1g whole cloves, "
    "30g coarse sea salt, 5ml kitchen vanilla extract.\n"
    "Method: 1) Dry-toast beans, cacao, cinnamon, cloves in a pan "
    "3 minutes until glossy; cool 10 minutes. "
    "2) Layer salt, beans, spices in a 250ml jar; bury the split pod. "
    "3) Drip extract over the top, seal 24 hours. "
    "4) Open and stir once daily; reseal at night.\n"
    "Scent: warm espresso first, then vanilla cream and cacao, "
    "cinnamon last - a hotel-lobby gourmand, never burnt or syrupy.\n"
    "Safety: room scent only, never on skin; keep from children "
    "and pets; no flame or heating needed.\n"
    "Refresh: add 1ml extract weekly, re-toast 1 minute if flat; "
    "replace beans after 14 days.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
