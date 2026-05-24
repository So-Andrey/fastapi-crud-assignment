# Assignment Architecture

In this project, you need to implement one module: `courses`.

The request goes through the layers in this order:

1. `router.py` accepts the HTTP request and calls a use case.
2. `use_cases/courses/*.py` describe user actions: create, get, list, update, or delete a course.
3. `services/courses.py` contains business logic.
4. `repositories/courses.py` works with the database.
5. `models.py` describes the `courses` table.
6. `schemas.py` describes API input and output data.

Rules:

- `router.py` must not contain SQL queries or business logic.
- `service` should not import FastAPI.
- `repository` should not know about HTTP status codes.
- All dependencies are wired in `depends.py`.
- Shared exceptions already exist in `src/core/utils/exceptions.py`.
- The shared base repository already exists in `src/core/repositories/base_repository.py`.

Minimum module structure:

```text
src/apps/courses/
├── __init__.py
├── depends.py
├── enums.py
├── exceptions.py
├── models.py
├── router.py
├── schemas.py
├── repositories/
│   ├── __init__.py
│   └── courses.py
├── services/
│   ├── __init__.py
│   └── courses.py
└── use_cases/
    ├── __init__.py
    └── courses/
        ├── __init__.py
        ├── create_course.py
        ├── delete_course.py
        ├── get_course.py
        ├── list_courses.py
        └── update_course.py
```
