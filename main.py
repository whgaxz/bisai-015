import os

ENTRY = (
    "Who touched the thermostat? It's 72 in here. "
    "I didn't pay to heat the whole street. "
    "Put on a sweater. -Dad"
)


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
