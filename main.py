"""Write the one-line pancake recipe entry."""

import os

LINE = (
    "Mix 120g flour, 1tsp baking powder, ¼tsp soda, 1tbsp sugar, "
    "¼tsp salt, 180ml buttermilk (2:3), 1 yolk, 30g brown butter; "
    "rest 10m, fold in whipped white last, fry 175°C, "
    "flip as edge bubbles pop, 1m."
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
