import os

TEXT = (
    "Ok. Ask your mother. And put the thermostat back to 68, "
    "I paid $214 last month, not to heat the whole street for Mrs. Lopez. "
    "Check your oil too. Love, Dad"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
