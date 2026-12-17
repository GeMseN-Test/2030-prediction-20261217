import os

LINE = (
    "By 2030 drone delivery takes 9 minutes, yet the package still "
    "needs a signature from whoever is in the shower."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
