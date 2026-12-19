"""One line: the worst advice I ever actually followed."""

import os

LINE = (
    "'Act natural,' my friend whispered at the airport, so I walked "
    "like a robot and got searched three times before boarding."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
