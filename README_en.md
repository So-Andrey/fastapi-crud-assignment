# Courses CRUD Assignment

Educational FastAPI boilerplate for a CRUD assignment: students need to implement course management.

The main assignment is in `TASK_en.md`; the architecture note is in `ARCHITECTURE_en.md`.

## Structure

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

## Quick Start

1. Prepare database environment variables:

```bash
cd db
cp .env.example .env
docker compose up -d
```

On Windows you can use:

```powershell
Copy-Item .env.example .env
```

2. Prepare backend environment variables:

```bash
cd ../backend
cp .env.example .env
uv sync
```

On Windows:

```powershell
Copy-Item .env.example .env
```

3. After implementing the model and migrations:

```bash
uv run alembic revision --autogenerate -m "create courses table"
uv run alembic upgrade head
```

4. Run the backend:

```bash
./run.sh
```

On Windows you can run:

```powershell
uv run granian src.main:app --interface asgi --host 0.0.0.0 --port 8080 --reload
```

Swagger UI will be available at:

```text
http://localhost:8080/docs
```

## Publishing to GitHub

```bash
git init
git add .
git commit -m "Add courses CRUD assignment"
git branch -M main
git remote add origin <repository-url>
git push -u origin main
```
