"""Write the one-line pancake recipe entry."""

import os

LINE = (
    "Mix 120g flour, 1 tsp baking powder, ½ tsp soda, 1tbsp sugar, "
    "½tsp salt, 180ml buttermilk (2:3), 1 yolk, 30g brown butter; "
    "rest 10min, fold in whipped white, fry med-low 175°C, "
    "flip when bubbles pop."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
