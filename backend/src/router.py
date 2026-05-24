"""
Основной модуль для роутов приложения.
Main module for application routes.
"""

from fastapi import FastAPI

# TODO: когда реализуете courses/router.py, импортируйте роутер здесь.
# TODO: when you implement courses/router.py, import the router here.
# from src.apps.courses.router import router as courses_router


def apply_routes(app: FastAPI) -> FastAPI:
    """
    Применяем роуты приложения.
    Apply application routes.
    """

    # TODO: подключите courses_router.
    # TODO: include courses_router.
    # app.include_router(courses_router)
    return app
