"""Write the fridge's earnest dating line to the output file."""

import os

LINE = "Date him: he reheats your dumpling at 2:47; apology included."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("included.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
