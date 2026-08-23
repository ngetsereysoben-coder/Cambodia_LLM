import json
import hashlib
import re
from pathlib import Path
from collections import Counter


# ============================================================
# INPUT FILES
# ============================================================

OLD_DATASET = Path(
    "data/cleaned/cambodia_fast_balanced_dataset.json"
)

NEW_DATASET = Path(
    "data/cleaned/cambodia_final_sources_dataset.json"
)

OUTPUT_FILE = Path(
    "data/cleaned/cambodia_final_100k_dataset.json"
)


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = text.strip()
    return text


def text_hash(text):
    normalized = normalize_text(text)

    return hashlib.sha256(
        normalized.encode("utf-8")
    ).hexdigest()


# ============================================================
# LOAD DATA
# ============================================================

def load_json(path):

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# ============================================================
# MAIN
# ============================================================

def main():

    print("==============================")
    print("BUILDING FINAL DATASET")
    print("==============================")

    print("Loading existing dataset...")

    old_data = load_json(
        OLD_DATASET
    )

    print(
        f"Existing records: {len(old_data)}"
    )

    print("Loading new-source dataset...")

    new_data = load_json(
        NEW_DATASET
    )

    print(
        f"New records: {len(new_data)}"
    )

    combined = old_data + new_data

    print(
        f"Combined records: "
        f"{len(combined)}"
    )


    # ========================================================
    # DEDUPLICATION
    # ========================================================

    print()
    print("Removing duplicate records...")

    seen = set()
    final_data = []

    duplicates = 0

    for item in combined:

        text = item.get(
            "text",
            ""
        )

        if not text.strip():
            continue

        fingerprint = text_hash(
            text
        )

        if fingerprint in seen:

            duplicates += 1
            continue

        seen.add(
            fingerprint
        )

        final_data.append(
            item
        )


    print(
        f"Duplicates removed: "
        f"{duplicates}"
    )

    print(
        f"Unique records: "
        f"{len(final_data)}"
    )


    # ========================================================
    # REBUILD IDS
    # ========================================================

    print()
    print("Rebuilding record IDs...")

    for index, item in enumerate(
        final_data,
        start=1
    ):

        item["id"] = str(index)


    # ========================================================
    # STATISTICS
    # ========================================================

    categories = Counter(
        item.get(
            "category",
            "Unknown"
        )
        for item in final_data
    )

    sources = Counter(
        item.get(
            "source",
            "Unknown"
        )
        for item in final_data
    )


    # ========================================================
    # SAVE
    # ========================================================

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            final_data,
            file,
            ensure_ascii=False,
            indent=2
        )


    # ========================================================
    # REPORT
    # ========================================================

    print()
    print("==============================")
    print("FINAL DATASET COMPLETE")
    print("==============================")

    print(
        f"Total unique records: "
        f"{len(final_data)}"
    )

    print()
    print("Records by category:")

    for category, count in categories.most_common():

        print(
            f"  {category}: {count}"
        )

    print()
    print("Records by source:")

    for source, count in sources.most_common():

        print(
            f"  {source}: {count}"
        )

    print()
    print(
        f"Saved to: {OUTPUT_FILE}"
    )

    print("==============================")


    # ========================================================
    # CHECK 100,000 REQUIREMENT
    # ========================================================

    if len(final_data) >= 100000:

        print()
        print(
            "SUCCESS: Dataset contains "
            "at least 100,000 unique records."
        )

    else:

        remaining = (
            100000 - len(final_data)
        )

        print()
        print(
            "Dataset is below 100,000 "
            f"by {remaining} records."
        )


if __name__ == "__main__":
    main()