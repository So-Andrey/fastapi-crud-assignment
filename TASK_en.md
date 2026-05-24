# Assignment: Courses CRUD with FastAPI

## Goal

Implement a course microservice using the provided FastAPI boilerplate. The service must contain only CRUD operations for courses. Lessons, groups, students, teachers, photos, authentication, and other microservices are not needed.

## What Is Provided

The `backend` folder already contains:

- a FastAPI application;
- PostgreSQL connection setup;
- base Pydantic schemas;
- a base SQLAlchemy repository;
- a shared exception handler;
- Alembic migrations setup;
- empty starter files for the `courses` module.

The `db` folder contains `docker-compose.yml` for PostgreSQL.

The `examples/news_reference` folder contains an example module with a similar architecture. It is reference material only and must not be connected to the application.

## Course Model

The database must contain a `courses` table.

Course fields:

| Field | Type | Rules |
| --- | --- | --- |
| `id` | UUID | primary key |
| `name` | text | required, unique |
| `description` | text | required |
| `age_category` | enum | `All`, `SixPlus`, `TwelvePlus` |
| `price` | integer or null | course price |
| `author_name` | text or null | author name |

For `price`, keep this validation rule: the value can be `null` or a number `>= 0`.

## API

All endpoints must be under `/api/courses`.

### POST `/api/courses/`

Create a course.

Request body:

```json
{
  "name": "Python Start",
  "description": "Python basics",
  "age_category": "TwelvePlus",
  "price": 12000,
  "author_name": "Course instructor"
}
```

Successful response:

- status `201`;
- the full course with all fields.

Errors:

- if a course with the same `name` already exists, return `409`.

### GET `/api/courses/`

Get a paginated list of courses.

Query parameters:

- `limit`, default `10`;
- `offset`, default `0`.

Successful response:

- status `200`;
- an object with `objects` and `count`;
- objects must contain only `id` and `name`.

Example:

```json
{
  "objects": [
    {
      "id": "92fd4d6d-564f-4a4f-a3dc-b36f6a12ec48",
      "name": "Python Start"
    }
  ],
  "count": 1
}
```

### GET `/api/courses/{course_id}`

Get one course by `id`.

Successful response:

- status `200`;
- the full course with all fields.

Errors:

- if the course does not exist, return `404`.

### PUT `/api/courses/{course_id}`

Update a course.

The request body is the same as in `POST`.

Successful response:

- status `200`;
- the full updated course.

Errors:

- if the course does not exist, return `404`;
- if a course with the same `name` already exists, return `409`.

### DELETE `/api/courses/{course_id}`

Delete a course by `id`.

Successful response:

- status `204`;
- empty response body.

If the course does not exist, no special error is required.

## What To Implement

Fill in these files:

- `backend/src/apps/courses/repositories/courses.py`;
- `backend/src/apps/courses/services/courses.py`;
- `backend/src/apps/courses/use_cases/courses/create_course.py`;
- `backend/src/apps/courses/use_cases/courses/delete_course.py`;
- `backend/src/apps/courses/use_cases/courses/get_course.py`;
- `backend/src/apps/courses/use_cases/courses/list_courses.py`;
- `backend/src/apps/courses/use_cases/courses/update_course.py`;
- `backend/src/apps/courses/depends.py`;
- `backend/src/apps/courses/enums.py`;
- `backend/src/apps/courses/exceptions.py`, if you need custom errors;
- `backend/src/apps/courses/models.py`;
- `backend/src/apps/courses/router.py`;
- `backend/src/apps/courses/schemas.py`.

Also connect the courses router in:

- `backend/src/router.py`.

And import the Course model for Alembic autogeneration in:

- `backend/migrations/env.py`.

## Layer Hints

`models.py`:

- create `Course`;
- inherit from `Base`;
- for UUID, you may override the `id` field directly in the model;
- use `sqlalchemy.Enum` for `AgeCategory`;
- add `unique=True` for `name`.

`schemas.py`:

- create `CourseBaseSchema` with shared course fields;
- create `CourseCreateSchema` for the `POST` body;
- create `CourseUpdateSchema` for the `PUT` body;
- create `CourseUpdateDBSchema` with an `id` field, because the base repository updates records by `id`;
- create a full read schema;
- create a short list schema with `id` and `name`;
- for pagination, you can use `PaginationResultSchema` from `src.core.schemas`.

`repositories/courses.py`:

- use `BaseRepositoryImpl`;
- base methods `create`, `get`, `update`, `delete` already exist;
- for paginated list output, you can add a separate method that returns only `id`, `name`, and the total count.

`services/courses.py`:

- the service calls the repository;
- it must contain `create`, `get`, `list`, `update`, `delete`.

`use_cases/courses/*.py`:

- create one file for each action;
- in each file, describe a Protocol and a use case class;
- the use case calls the service.

`depends.py`:

- wire FastAPI dependencies: repository -> service -> use cases.

`router.py`:

- endpoints must not work with the repository directly;
- endpoints must receive use cases through `Depends`.

## Migrations

After implementing the model, create a migration:

```bash
uv run alembic revision --autogenerate -m "create courses table"
```

Apply the migration:

```bash
uv run alembic upgrade head
```

Before autogeneration, make sure `Course` is imported in `backend/migrations/env.py`.

## How To Check

You can use Swagger UI:

- `http://localhost:8080/docs`

You can also use:

- DBeaver to inspect the `courses` table;
- Postman to manually test requests.

Minimum checklist:

- the application starts;
- migration creates the `courses` table;
- `POST /api/courses/` creates a course;
- repeated `POST` with the same `name` returns `409`;
- `GET /api/courses/` returns a paginated list with `id` and `name`;
- `GET /api/courses/{course_id}` returns the full course;
- `GET` for a nonexistent `id` returns `404`;
- `PUT /api/courses/{course_id}` updates the course;
- `DELETE /api/courses/{course_id}` returns `204`.
