"""Write the entry text to /output/entry.txt."""

import os

ENTRY = (
    'My vacuum judges my floors, my watch judges my sleep, and my fridge ordered kale without asking: 3 robots moved in and immediately became my parents.'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
