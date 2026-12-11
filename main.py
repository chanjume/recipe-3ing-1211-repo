import os

ENTRY = (
    "Char 3cm cabbage wedges dry 5 min/side till black-edged; "
    "baste 2 min in 60g brown butter, finish 1 tsp flaky salt: "
    "sweet, nutty, a $28 steakhouse side."
)


def main():
    # One line, three ingredients: cabbage, brown butter, flaky salt.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
