"""Copy records with keys ch:row:* from Redis to ClickHouse (Task 2, direction 2)."""
import json

from common import get_clickhouse_client, get_redis_client


def main() -> None:
    redis_client = get_redis_client()
    ch = get_clickhouse_client()

    ch.command("""
        CREATE TABLE IF NOT EXISTS redis_imported
        (
            id UInt32,
            name String
        )
        ENGINE = MergeTree()
        ORDER BY id
    """)

    rows = []
    for key in sorted(redis_client.scan_iter(match="ch:row:*")):
        value = redis_client.get(key)
        if value is None:
            continue
        record = json.loads(value)
        rows.append([int(record["id"]), str(record["name"])])

    if rows:
        ch.insert("redis_imported", rows, column_names=["id", "name"])

    print(f"Copied {len(rows)} rows from Redis to ClickHouse.redis_imported.")


if __name__ == "__main__":
    main()
