import os

ENTRY = (
    "Seven days without water — I'm not a houseplant anymore, "
    "I'm a before photo with a grudge."
)


def main():
    # One brittle, dignified text from a plant forgotten for a week.
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
