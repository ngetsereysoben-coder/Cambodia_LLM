import json
from collections import Counter
from pathlib import Path

DATA_FILE = Path("data/cleaned/cambodia_multisource_dataset.json")


def main():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    print("==============================")
    print("DATASET QUALITY CHECK")
    print("==============================")

    print(f"Total records: {len(data)}")

    unique_urls = set(item["url"] for item in data)
    unique_texts = set(item["text"] for item in data)

    print(f"Unique URLs: {len(unique_urls)}")
    print(f"Unique texts: {len(unique_texts)}")

    duplicate_texts = len(data) - len(unique_texts)

    print(f"Duplicate text records: {duplicate_texts}")

    sources = Counter(item["source"] for item in data)

    print("\nRecords by source:")

    for source, count in sources.items():
        print(f"{source}: {count}")

    print("==============================")


if __name__ == "__main__":
    main()