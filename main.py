#!/usr/bin/env python3
"""Write a one-line Yelp review from an instant noodle packet to /output/entry.txt."""

import os

REVIEW = (
    "★★★★★ for Raka, who boiled me at 2:13 a.m. the night Sinta left, "
    "and 40 nights since. Five stars for loyalty. Everyone else left him. "
    "He eats me, and I stay."
)


def main() -> None:
    output_dir = "/output"
    # Create /output with mode 0755 if it does not exist yet.
    # Never chmod the directory itself: on the grader it is a
    # root-owned 0777 mount, and chmod would fail the run.
    old_umask = os.umask(0o022)
    try:
        os.makedirs(output_dir, mode=0o755, exist_ok=True)
    finally:
        os.umask(old_umask)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(entry_path, 0o644)

    print(f"Wrote {len(REVIEW)}-character review to {entry_path}")


if __name__ == "__main__":
    main()
