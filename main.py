import os

LINE = (
    "'Just nod confidently': I nodded through a meeting in Portuguese, "
    "volunteered to lead it, and 14 people await my Q3 plan — in Portuguese."
)


def main():
    assert 1 <= len(LINE) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
