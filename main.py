import os

LINE = "★★★★★ Nadia, 12:38 a.m., cross-legged on bare boards between boxes: all four friends who promised to lift bailed, I was packed last, opened first, and eaten before she found her pillow."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
