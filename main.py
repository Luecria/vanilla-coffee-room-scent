"""Make.fun entry for a vanilla-coffee room scent recipe."""

ENTRY = 'Vanilla-Coffee Room Scent (room use only)\nSimmer 2 cups water, 2 tbsp coarsely crushed coffee beans, 1 cinnamon stick, 4 strips orange peel, 1 tbsp brown sugar, and 1/2 tsp vanilla extract in a small saucepan. Bring to a gentle simmer over low heat, then keep uncovered at the lowest simmer for 20-30 minutes, adding 1/4 cup hot water if the liquid gets low. Never let it boil dry or burn. The aroma is warm and roasty, with soft vanilla sweetness and a bright citrus finish. Refresh: add 1/2 cup hot water and warm gently for 10 minutes. Store cooled, strained liquid in a sealed jar in the refrigerator for up to 3 days; reheat gently. Room scent only: do not apply to skin, and keep away from flames and flammable solvents. A warm, refined touch. Warm vanilla-coffee room aroma.'

assert len(ENTRY) <= 800

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
