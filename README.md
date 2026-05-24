# Courses CRUD Assignment

Учебный бойлерплейт для задания по FastAPI: нужно реализовать CRUD для курсов.

Основное задание находится в `TASK.md`, архитектурная памятка - в `ARCHITECTURE.md`.
English versions: `TASK_en.md`, `ARCHITECTURE_en.md`, `README_en.md`.

## Структура

```text
.
├── TASK.md
├── TASK_en.md
├── ARCHITECTURE.md
├── ARCHITECTURE_en.md
├── backend/
│   ├── src/
│   ├── migrations/
│   ├── pyproject.toml
│   └── run.sh
├── examples/
│   └── news_reference/
└── db/
    └── docker-compose.yml
```

## Быстрый старт

1. Подготовьте переменные окружения для базы:

```bash
cd db
cp .env.example .env
docker compose up -d
```

На Windows вместо `cp` можно использовать:

```powershell
Copy-Item .env.example .env
```

2. Подготовьте переменные окружения backend:

```bash
cd ../backend
cp .env.example .env
uv sync
```

На Windows:

```powershell
Copy-Item .env.example .env
```

3. После реализации модели и миграций:

```bash
uv run alembic revision --autogenerate -m "create courses table"
uv run alembic upgrade head
```

4. Запуск backend:

```bash
./run.sh
```

На Windows можно запустить так:

```powershell
uv run granian src.main:app --interface asgi --host 0.0.0.0 --port 8080 --reload
```

Swagger UI будет доступен по адресу:

```text
http://localhost:8080/docs
```

## Публикация на GitHub

```bash
git init
git add .
git commit -m "Add courses CRUD assignment"
git branch -M main
git remote add origin <repository-url>
git push -u origin main
```
