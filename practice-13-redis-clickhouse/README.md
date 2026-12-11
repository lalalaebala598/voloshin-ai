# Практическое занятие №13. Redis и ClickHouse

Проект для выполнения задания по дисциплине «Технологии обработки больших данных».

## Что реализовано

1. Запуск Redis и Redis Insight в отдельных контейнерах Docker.
2. Загрузка строк CSV в Redis: ключи `row:<номер>`, значения — JSON с данными строки.
3. Экспорт данных из ClickHouse в Redis.
4. Обратный перенос записей из Redis в ClickHouse.

## Запуск в GitHub Codespaces

Откройте репозиторий в Codespaces: **Code → Codespaces → Create codespace on main**.

В терминале Codespaces:

```bash
cd practice-13-redis-clickhouse
docker compose up -d
docker compose ps
```

Redis доступен внутри Docker-сети на `redis:6379`. Redis Insight откройте по порту **5540** (в Codespaces используйте вкладку Ports → Open in Browser).

В Redis Insight создайте подключение:
- Host: `redis`
- Port: `6379`
- Database: `0`

Проверить CLI:

```bash
docker compose exec redis redis-cli
SET user:1 "ivan"
SET user:2 "aleks"
GET user:1
GET user:2
```

## Python-окружение

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Задача 1. CSV → Redis

Положите CSV-файл в каталог `data/` (пример уже включён) и запустите:

```bash
python src/csv_to_redis.py data/example.csv
```

Каждая строка помещается в Redis отдельно. Ключи имеют вид `row:0`, `row:1` и т.д.; значения хранят поля строки в JSON.

## ClickHouse

Сервис ClickHouse включён в Docker Compose для самостоятельной проверки обмена данными. После запуска создайте таблицу и загрузите пример:

```bash
docker compose exec clickhouse clickhouse-client --user click --password click --query "CREATE TABLE IF NOT EXISTS test_table (id UInt8, name String) ENGINE=MergeTree() ORDER BY id"
docker compose exec clickhouse clickhouse-client --user click --password click --query "INSERT INTO test_table VALUES (1, 'Иван'), (2, 'Алексей'), (3, 'Мария')"
```

Переменные подключения заданы в `.env.example`. Скопируйте его в `.env` при необходимости изменения параметров.

## Задача 2. ClickHouse ↔ Redis

Экспорт из ClickHouse в Redis:

```bash
python src/clickhouse_to_redis.py
```

Импорт из Redis обратно в ClickHouse:

```bash
python src/redis_to_clickhouse.py
```

Скрипт обратного переноса читает ключи `ch:row:*` и вставляет записи в `redis_imported`. Перед повторной проверкой можно очистить целевую таблицу:

```bash
docker compose exec clickhouse clickhouse-client --user click --password click --query "TRUNCATE TABLE IF EXISTS redis_imported"
```

## Остановка контейнеров

```bash
docker compose down
```

Для удаления также данных контейнеров/томов (осторожно: удалит локальные данные Redis и ClickHouse):

```bash
docker compose down -v
```

## Важное замечание

GitHub Codespaces предоставляет среду разработки, а Docker Compose поднимает сервисы внутри неё. Сетевые адреса `localhost` и `redis` различаются: Python-скрипты запускаются в Codespace и подключаются к опубликованным портам на `localhost`, а Redis Insight из Docker-сети подключается к Redis по имени `redis`.
