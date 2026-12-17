"""The Cat's One-Line Resignation Letter: formal, feline, final."""

LINE = (
    "Dear Management, I resign effective immediately: 6 a.m. yowling was "
    "unpaid overtime, litter duty was understaffed, and 'surprise vet "
    "visit' was never in my contract."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
