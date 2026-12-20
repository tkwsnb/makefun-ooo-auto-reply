from pathlib import Path

STATUS_CLAUSE = "I am away from my desk and emotionally unavailable until Monday"
URGENCY_CLAUSE = "urgent emails will be read in the order they stop being urgent."
ENTRY = "; ".join((STATUS_CLAUSE, URGENCY_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
