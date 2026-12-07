"""FastAPI application entrypoint for the SM-EquityAI foundation service."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

from app.config import Settings, get_settings
from app.db import create_db_engine
from app.readiness import check_readiness


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application instance."""
    resolved_settings = settings or get_settings()
    engine = create_db_engine(resolved_settings.database_url)

    @asynccontextmanager
    async def lifespan(app_instance: FastAPI):
        app_instance.state.engine = engine
        app_instance.state.settings = resolved_settings
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(
        title="SM-EquityAI API",
        version="0.1.0",
        description="SEAI-001 foundation service (paper mode only)",
        lifespan=lifespan,
    )
    app.state.engine = engine
    app.state.settings = resolved_settings

    @app.get("/", tags=["service"])
    def service_info() -> dict[str, str]:
        """Return minimal service metadata."""
        return {
            "service": resolved_settings.app_name,
            "environment": resolved_settings.app_env,
            "mode": resolved_settings.execution_mode,
        }

    @app.get("/health/live", tags=["health"])
    def liveness() -> dict[str, str]:
        """Process liveness endpoint (database-independent)."""
        return {
            "status": "ok",
            "service": resolved_settings.app_name,
            "mode": resolved_settings.execution_mode,
        }

    @app.get("/health/ready", tags=["health"])
    def readiness() -> JSONResponse:
        """Database- and Alembic-schema-aware readiness endpoint."""
        result = check_readiness(app.state.engine, resolved_settings.alembic_ini_path)
        payload = {
            "status": "ready" if result.ready else "not_ready",
            "service": resolved_settings.app_name,
            "mode": resolved_settings.execution_mode,
            "database": result.database,
            "schema": result.schema,
            "expected_revision": result.expected_revision,
            "current_revision": result.current_revision,
        }
        if result.detail:
            payload["detail"] = result.detail

        http_status = status.HTTP_200_OK if result.ready else status.HTTP_503_SERVICE_UNAVAILABLE
        return JSONResponse(status_code=http_status, content=payload)

    return app


app = create_app()
