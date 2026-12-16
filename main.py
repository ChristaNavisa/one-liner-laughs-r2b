import os

LINE = (
    "At 7:12, Maya put four tiny socks on Biscuit and said, "
    "'He's not overdressed, he's networking,' then paid the "
    "neighbor's kid two crackers to judge his hallway fashion show."
)


def main():
    """Write the one-liner (172 chars, single sentence) to the entry file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
        f.write("\n")


if __name__ == "__main__":
    main()
