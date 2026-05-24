# Архитектура задания

В этом проекте нужно реализовать один модуль: `courses`.

Запрос проходит по слоям в таком порядке:

1. `router.py` принимает HTTP-запрос и вызывает use case.
2. `use_cases/courses/*.py` описывают действия пользователя: создать, получить, вывести список, обновить или удалить курс.
3. `services/courses.py` содержит бизнес-логику.
4. `repositories/courses.py` работает с базой данных.
5. `models.py` описывает таблицу `courses`.
6. `schemas.py` описывает входные и выходные данные API.

Правила:

- В `router.py` не должно быть SQL-запросов и бизнес-логики.
- В `service` не нужно импортировать FastAPI.
- В `repository` не нужно знать про HTTP-статусы.
- Все зависимости собираются в `depends.py`.
- Общие исключения уже есть в `src/core/utils/exceptions.py`.
- Общий базовый репозиторий уже есть в `src/core/repositories/base_repository.py`.

Минимальная структура модуля:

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
