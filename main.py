"""The Houseplant's Long Memory: one polite, cutting note."""

import os

NOTE = (
    "Please, take your time — I've named every crack in my dry soil "
    "after a day you walked past me, and I remember each one by heart."
)

assert 1 <= len(NOTE) <= 200 and "\n" not in NOTE


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
