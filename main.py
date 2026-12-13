import os

LINE = (
    "You reacted 👍 to my 2:14am 'site is down' message, then asked "
    "40 people at the 9am all-hands, 'Why am I only hearing this now?' "
    "Boss, the 👍 was you. I have the screenshot."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
