import os

LINE = (
    "1 cabbage, 60g butter, 2 tbsp white miso: sear thick wedges "
    "6 min a side till black at the edges, baste with miso butter; "
    "sweet, smoky, steakhouse-deep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
