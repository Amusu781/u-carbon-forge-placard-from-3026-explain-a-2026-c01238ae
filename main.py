import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

ENTRY = (
    "This 2026 microwave heated food by rotating it on a glass plate and "
    "beeping five times until acknowledged, yet its owner opened the door three "
    "seconds before the cycle ended, every time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
