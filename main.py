import os

LINE = "★☆☆☆☆ Told me to sit, fed me one steak, called me a good boy, and left me in this cave for 200 in-game days. Still sitting. Still a good boy. Would not be tamed again."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
