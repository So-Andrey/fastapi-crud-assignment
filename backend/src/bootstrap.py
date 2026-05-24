from contextlib import asynccontextmanager

from fastapi import FastAPI

from .core.loggers import set_logging
from .middleware import apply_middleware
from .exceptions import apply_exceptions_handlers
from .router import apply_routes


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Предварительная инициализация приложения.
    Application startup initialization.
    """
    set_logging()

    yield


def create_app() -> FastAPI:
    app = FastAPI(
        lifespan=lifespan,
        docs_url='/docs',
        openapi_url='/docs.json',
    )

    app = apply_routes(apply_exceptions_handlers(apply_middleware(app)))

    return app
