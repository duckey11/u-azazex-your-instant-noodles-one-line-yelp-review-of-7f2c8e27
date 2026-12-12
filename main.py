import os

LINE = "5 stars: Dimas ate me in a hospital corridor at 3:40 a.m. the night his daughter was born and framed my empty, sauce-stained packet above her crib; 1 star: he still calls me junk food."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
