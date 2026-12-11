"""Shared connection helpers for the practice project."""
import os

import clickhouse_connect
import redis


def get_redis_client() -> redis.Redis:
    client = redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        db=int(os.getenv("REDIS_DB", "0")),
        decode_responses=True,
    )
    client.ping()
    return client


def get_clickhouse_client():
    client = clickhouse_connect.get_client(
        host=os.getenv("CLICKHOUSE_HOST", "localhost"),
        port=int(os.getenv("CLICKHOUSE_PORT", "8123")),
        username=os.getenv("CLICKHOUSE_USER", "click"),
        password=os.getenv("CLICKHOUSE_PASSWORD", "click"),
        database=os.getenv("CLICKHOUSE_DATABASE", "default"),
    )
    client.command("SELECT 1")
    return client
