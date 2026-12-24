from fastapi import FastAPI

from tasks.api import health
from tasks.api.v1.router import api_v1_router
from tasks.core.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()  # load settings

    app = FastAPI(
        title=settings.app_name,
        # hide docs in production
        docs_url="/docs" if settings.app_env != "production" else None,
        redoc_url="/redoc" if settings.app_env != "production" else None,
    )

    app.include_router(health.router)  # opertional routes

    app.include_router(api_v1_router, prefix=settings.api_v1_prefix)

    return app


app = create_app()
