#!/usr/bin/env python3
import os

LINE = "1 star: Raka demoted me to backup dinner. 5 stars: at 2:13 a.m., after 3 failed omelettes and 1 smoke alarm, he promoted me and whispered, 'You're management now.'"

def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
