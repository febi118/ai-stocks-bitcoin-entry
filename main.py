import os

LINE = (
    "AI stocks will beat Bitcoin over the next 12 months: AI collects "
    "rent on every model—chips, power, cloud—while Bitcoin runs on "
    "belief, and belief doesn't compound."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
