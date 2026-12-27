import os

LINE = (
    "You shop for a disciplined stranger, fill me with his kale and "
    "quinoa, then open me at 2 a.m. in your underwear asking why "
    "none of it has turned into pizza yet."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
