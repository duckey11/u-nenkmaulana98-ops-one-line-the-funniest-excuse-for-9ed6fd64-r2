import os

LINE = (
    "Sorry I'm late: at 7:05 my landlord Budi locked me in to test his "
    "new padlock, and 47 minutes later the locksmith was locked in "
    "with us, calmly eating my breakfast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
