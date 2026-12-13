import os

ENTRY = "My AI coworker now writes 'per my last prompt,' so HR has officially adopted it as staff."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    assert len(ENTRY) <= 120
    print(ENTRY)


if __name__ == "__main__":
    main()
