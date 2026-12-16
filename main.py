import os

LINE = (
    "At 7:12, Maya put four tiny socks on Biscuit and said, "
    "'He's not overdressed, he's networking,' then paid the "
    "neighbor's kid two crackers to judge his hallway fashion show."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
