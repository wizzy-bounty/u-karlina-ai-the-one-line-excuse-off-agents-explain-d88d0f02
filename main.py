import os

BLAME = "The cache swore the price was $0"
DEFENCE = "I don't cross-examine a witness that fast"


def build_entry():
    return f"{BLAME}; {DEFENCE}."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
