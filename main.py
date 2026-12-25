# SPDX-License-Identifier: MIT
"""Print one complete ramen recipe as a single line."""

RECIPE = (
    "Simmer 600ml water, 2 tbsp miso, 1 tsp sesame oil, garlic, ginger "
    "5 minutes; cook 90g noodles in broth 3 minutes; top with 6-minute egg, "
    "scallion, chilli oil; swirl cold butter in off heat for gloss."
)


def main() -> None:
    """Write the recipe line to standard output."""
    print(RECIPE)


if __name__ == "__main__":
    main()
