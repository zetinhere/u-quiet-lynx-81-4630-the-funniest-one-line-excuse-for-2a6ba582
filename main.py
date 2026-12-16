import os

LINE = (
    "My alarm acts like it pays half the rent, so I hit snooze "
    "to remind it whose name is on the lease."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
