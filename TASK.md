# Задание: CRUD для courses на FastAPI

## Цель

Реализовать микросервис курсов по готовому FastAPI-бойлерплейту. В сервисе нужен только CRUD для курсов. Уроки, группы, ученики, преподаватели, фотографии, авторизация и другие микросервисы в этом задании не нужны.

## Что дано

В папке `backend` уже есть:

- FastAPI-приложение;
- подключение к PostgreSQL;
- базовые Pydantic-схемы;
- базовый SQLAlchemy-репозиторий;
- обработчик общих исключений;
- Alembic для миграций;
- пустые файлы-заготовки для модуля `courses`.

В папке `db` лежит `docker-compose.yml` для PostgreSQL.

В папке `examples/news_reference` лежит пример модуля с похожей архитектурой. Это справочный материал, его не нужно подключать к приложению.

## Модель Course

В базе данных должна быть таблица `courses`.

Поля курса:

| Поле | Тип | Правила |
| --- | --- | --- |
| `id` | UUID | primary key |
| `name` | text | обязательно, уникально |
| `description` | text | обязательно |
| `age_category` | enum | `All`, `SixPlus`, `TwelvePlus` |
| `price` | integer или null | цена курса |
| `author_name` | text или null | имя автора |

Для `price` оставьте проверку: значение может быть `null` или числом `>= 0`.

## API

Все endpoint должны быть внутри `/api/courses`.

### POST `/api/courses/`

Создать курс.

Тело запроса:

```json
{
  "name": "Python Start",
  "description": "Основы Python",
  "age_category": "TwelvePlus",
  "price": 12000,
  "author_name": "Преподаватель курса"
}
```

Успешный ответ:

- статус `201`;
- полный курс со всеми полями.

Ошибки:

- если курс с таким `name` уже существует, вернуть `409`.

### GET `/api/courses/`

Получить список курсов с пагинацией.

Query-параметры:

- `limit`, по умолчанию `10`;
- `offset`, по умолчанию `0`.

Успешный ответ:

- статус `200`;
- объект с полями `objects` и `count`;
- в `objects` должны быть только `id` и `name`.

Пример:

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

Получить один курс по `id`.

Успешный ответ:

- статус `200`;
- полный курс со всеми полями.

Ошибки:

- если курса нет, вернуть `404`.

### PUT `/api/courses/{course_id}`

Обновить курс.

Тело запроса такое же, как в `POST`.

Успешный ответ:

- статус `200`;
- полный обновленный курс.

Ошибки:

- если курса нет, вернуть `404`;
- если курс с таким `name` уже существует, вернуть `409`.

### DELETE `/api/courses/{course_id}`

Удалить курс по `id`.

Успешный ответ:

- статус `204`;
- тело ответа пустое.

Если курса нет, отдельную ошибку выводить не нужно.

## Что нужно реализовать

Заполните файлы:

- `backend/src/apps/courses/repositories/courses.py`;
- `backend/src/apps/courses/services/courses.py`;
- `backend/src/apps/courses/use_cases/courses/create_course.py`;
- `backend/src/apps/courses/use_cases/courses/delete_course.py`;
- `backend/src/apps/courses/use_cases/courses/get_course.py`;
- `backend/src/apps/courses/use_cases/courses/list_courses.py`;
- `backend/src/apps/courses/use_cases/courses/update_course.py`;
- `backend/src/apps/courses/depends.py`;
- `backend/src/apps/courses/enums.py`;
- `backend/src/apps/courses/exceptions.py`, если понадобятся свои ошибки;
- `backend/src/apps/courses/models.py`;
- `backend/src/apps/courses/router.py`;
- `backend/src/apps/courses/schemas.py`.

Также нужно подключить роутер курсов в:

- `backend/src/router.py`.

И подключить модель Course для автогенерации миграций в:

- `backend/migrations/env.py`.

## Подсказки по слоям

`models.py`:

- создайте `Course`;
- наследуйтесь от `Base`;
- для UUID можно переопределить поле `id` прямо в модели;
- используйте `sqlalchemy.Enum` для `AgeCategory`;
- добавьте `unique=True` для `name`.

`schemas.py`:

- создайте `CourseBaseSchema` с общими полями курса;
- создайте `CourseCreateSchema` для тела `POST`;
- создайте `CourseUpdateSchema` для тела `PUT`;
- создайте `CourseUpdateDBSchema` с полем `id`, потому что базовый репозиторий обновляет запись по `id`;
- создайте полную схему чтения курса;
- создайте короткую схему списка с `id` и `name`;
- для пагинации можно использовать `PaginationResultSchema` из `src.core.schemas`.

`repositories/courses.py`:

- используйте `BaseRepositoryImpl`;
- базовые методы `create`, `get`, `update`, `delete` уже есть;
- для списка с пагинацией можно написать отдельный метод, который возвращает только `id`, `name` и общее количество.

`services/courses.py`:

- сервис вызывает репозиторий;
- здесь должны быть методы `create`, `get`, `list`, `update`, `delete`.

`use_cases/courses/*.py`:

- сделайте отдельный файл для каждого действия;
- в каждом файле опишите Protocol и класс use case;
- use case вызывает сервис.

`depends.py`:

- соберите зависимости FastAPI: repository -> service -> use cases.

`router.py`:

- endpoint не должен работать напрямую с репозиторием;
- endpoint должен получать use case через `Depends`.

## Миграции

После реализации модели создайте миграцию:

```bash
uv run alembic revision --autogenerate -m "create courses table"
```

Примените миграцию:

```bash
uv run alembic upgrade head
```

Перед автогенерацией убедитесь, что `Course` импортирован в `backend/migrations/env.py`.

## Как проверить

Можно использовать Swagger UI:

- `http://localhost:8080/docs`

Также удобно использовать:

- DBeaver для просмотра таблицы `courses`;
- Postman для ручной проверки запросов.

Минимальный чек-лист:

- приложение запускается;
- миграция создает таблицу `courses`;
- `POST /api/courses/` создает курс;
- повторный `POST` с тем же `name` возвращает `409`;
- `GET /api/courses/` возвращает пагинированный список с `id` и `name`;
- `GET /api/courses/{course_id}` возвращает полный курс;
- `GET` по несуществующему `id` возвращает `404`;
- `PUT /api/courses/{course_id}` обновляет курс;
- `DELETE /api/courses/{course_id}` возвращает `204`.
