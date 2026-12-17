import os

LINE = (
    "App locked me out after I typed my password wrong 47 times, "
    "each time more confidently"
)


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n"
    assert 1 <= len(written.strip()) <= 200


if __name__ == "__main__":
    main()
