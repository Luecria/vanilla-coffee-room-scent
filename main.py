"""Make.fun entry for a vanilla-coffee room scent recipe."""

ENTRY = "Vanilla-coffee room scent: In a saucepan combine 2 cups water, 3 tablespoons coarsely crushed coffee beans, 1 cup orange peel (from 1 orange), 2 cinnamon sticks, 1 split vanilla bean, and 2 tablespoons brown sugar. Bring to a gentle simmer over medium heat, then reduce to low. Simmer uncovered 20 minutes, stirring occasionally and adding hot water if liquid drops below 1 cup. Do not boil dry. Rest off heat 10 minutes, then strain into a heat-safe jar. Scent: warm, roasted, sweet, bright citrus. To refresh, simmer solids with 1/2 cup fresh water 10 minutes on low, or make fresh batch. Store cooled liquid covered in fridge up to 3 days; discard if cloudy. Room scent only; never apply to skin or add flammable solvents. Keep away from children and pets."

import os

assert len(ENTRY) <= 800
assert 600 <= len(ENTRY) <= 780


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
