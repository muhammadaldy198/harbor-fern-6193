import os

NOTE = (
    "Priya, my fault: Marcus snoozed me through 214 mornings, "
    "so at 6:30 I retained lawyer Ms Hart "
    "and he lost custody of his mornings."
)


def main():
    assert 1 <= len(NOTE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
