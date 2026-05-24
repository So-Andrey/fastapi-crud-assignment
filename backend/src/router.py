"""
Основной модуль для роутов приложения.
"""

from fastapi import FastAPI

# TODO: когда реализуете courses/router.py, импортируйте роутер здесь:
# from src.apps.courses.router import router as courses_router


def apply_routes(app: FastAPI) -> FastAPI:
    """
    Применяем роуты приложения.
    """

    # TODO: подключите courses_router:
    # app.include_router(courses_router)
    return app
