import os

ENTRY = "Mum's soup said 'DO NOT TOUCH.' At 3:04 you ate half, topped it up with water, and blamed the cat you don't own."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY or not 1 <= len(written) <= 160:
        raise SystemExit("entry.txt failed read-back check")


if __name__ == "__main__":
    main()
