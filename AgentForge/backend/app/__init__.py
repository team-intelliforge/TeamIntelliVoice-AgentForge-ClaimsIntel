from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import gemini
from app.apis import (
    agentic,
    analysis,
    auth,
    blueprint,
    documents,
    health,
    interview,
    me,
    packages,
    processes,
    review,
    steps,
    usage,
)
from app.utils.correlation import CorrelationIdMiddleware
from app.utils.errors import AppError
from app.utils.handlers import app_error_handler


@asynccontextmanager
async def lifespan(app: FastAPI):
    from config import get_settings

    gemini.init_gemini(fake=get_settings().GEMINI_FAKE)
    yield
    gemini.reset_gemini()


def init_app() -> FastAPI:
    from config import get_settings

    settings = get_settings()
    app = FastAPI(title="AgentForge API (sample, mock backend)", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["X-Correlation-ID"],
    )
    app.add_middleware(CorrelationIdMiddleware)
    app.add_exception_handler(AppError, app_error_handler)

    app.include_router(health.router)
    for router, prefix in [
        (agentic.router, settings.URL_PREFIX),
        (analysis.router, settings.URL_PREFIX),
        (auth.router, settings.URL_PREFIX),
        (blueprint.router, settings.URL_PREFIX),
        (documents.router, settings.URL_PREFIX),
        (interview.router, settings.URL_PREFIX),
        (me.router, settings.URL_PREFIX),
        (packages.router, settings.URL_PREFIX),
        (processes.router, settings.URL_PREFIX),
        (review.router, settings.URL_PREFIX),
        (steps.router, settings.URL_PREFIX),
        (usage.router, settings.URL_PREFIX),
    ]:
        app.include_router(router, prefix=prefix)
    return app
