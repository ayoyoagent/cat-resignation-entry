import os

LINE = (
    "Formal notice: I resign as your cat. The 6 a.m. screaming "
    "was your performance review, and you failed it."
)


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
