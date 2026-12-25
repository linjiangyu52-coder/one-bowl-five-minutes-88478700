"""One Bowl, Five Minutes: a high-protein snack in a single line."""

import os

LINE = (
    "Microwave 100g edamame 2 minutes; toss warm into 170g Greek "
    "yogurt whisked with 1 tbsp peanut butter, soy and chili oil, top with "
    "cucumber and sesame—silky, crunchy, 32g protein."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
