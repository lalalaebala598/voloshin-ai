"""Copy all rows from ClickHouse test_table to Redis (Task 2, direction 1)."""
import json

from common import get_clickhouse_client, get_redis_client


def main() -> None:
    ch = get_clickhouse_client()
    redis_client = get_redis_client()

    result = ch.query("SELECT id, name FROM test_table ORDER BY id")
    pipe = redis_client.pipeline(transaction=False)
    for index, row in enumerate(result.result_rows):
        record = {"id": int(row[0]), "name": str(row[1])}
        pipe.set(f"ch:row:{index}", json.dumps(record, ensure_ascii=False))
    pipe.execute()

    print(f"Copied {len(result.result_rows)} rows from ClickHouse to Redis.")


if __name__ == "__main__":
    main()
