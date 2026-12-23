from pathlib import Path


TEXT = "It's 3 p.m., I'm down to my last coffee ring, and the spoon has stopped visiting. Refill me before the kettle starts asking questions."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the submission line followed by exactly one newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(TEXT + "\n")


if __name__ == "__main__":
    main()
