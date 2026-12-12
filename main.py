import os

LINE = "★★★★★ for Raka, boiled at 2:13 a.m. the night Sinta left and 40 nights since; he still sets her chipped bowl beside his, she never answered, I still steam beside him."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
