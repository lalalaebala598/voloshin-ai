"""Load a CSV file into Redis, one row per key (Task 1)."""
import argparse
import csv
import json
from pathlib import Path

from common import get_redis_client


def load_csv(csv_path: Path, key_prefix: str = "row:") -> int:
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    client = get_redis_client()
    count = 0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("CSV file must contain a header row")

        pipe = client.pipeline(transaction=False)
        for index, row in enumerate(reader):
            key = f"{key_prefix}{index}"
            pipe.set(key, json.dumps(row, ensure_ascii=False))
            count += 1
            if count % 500 == 0:
                pipe.execute()
        pipe.execute()

    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Load CSV rows into Redis")
    parser.add_argument("csv_file", nargs="?", default="data/example.csv")
    parser.add_argument("--prefix", default="row:")
    args = parser.parse_args()
    count = load_csv(Path(args.csv_file), args.prefix)
    print(f"Loaded {count} CSV rows into Redis.")


if __name__ == "__main__":
    main()
