import os

TEXT = (
    "Good Girl, inspired-by \u2014 50 ml EDP (20% oils)\n"
    "Oils (10 g total): tuberose 2.0 g, jasmine sambac 1.5 g, coffee 1.5 g, "
    "almond 1.5 g, tonka bean 1.5 g, cacao 1.0 g, vanilla 1.0 g. "
    "Perfumer's alcohol 40 g.\n"
    "1. Weigh each oil on a kitchen scale into a clean glass bottle: heart "
    "florals first, then coffee and cacao, then the sweet base.\n"
    "2. Add the alcohol, cap, and swirl gently \u2014 never shake hard.\n"
    "3. Macerate 4 weeks in a cool, dark cupboard; swirl once a week.\n"
    "4. Patch test: dab one drop on your inner forearm, wait 24 hours; wear "
    "only if there is no redness or itching.\n"
    "5. Strain through a coffee filter into a spray bottle. Keep away from "
    "eyes; do not use on broken skin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
