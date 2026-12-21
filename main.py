import os

LINE = (
    "Congratulations. Your mother cried, I finally fixed the porch "
    "light you ignored since March, and there's $20 in the glove box "
    "for gas. Don't tell her. - Dad"
)


def main():
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
