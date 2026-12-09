import os

# Four words, one room: the line is the whole entry.
# It is written to entry.txt so the judge has something to compare.
ENTRY = "Vacuum ate my homework"


def main():
    assert 1 <= len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
