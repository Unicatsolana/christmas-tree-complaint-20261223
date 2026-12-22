import os

LINE = (
    "Christmas morning, and I've held a crooked star, 200 blinking lights "
    "and Grandma's glass pickle for three weeks so Santa can get cookies "
    "for one visit."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
