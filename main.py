"""Text from Dad: the final boss."""

import os

TEXT = (
    "Ask your mother. If she says ask me, congratulations, you have "
    "reached the final boss, and the answer is still no."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(TEXT + "\n")


if __name__ == "__main__":
    main()
