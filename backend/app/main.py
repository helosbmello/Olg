from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.api.v1.endpoints.minimax import router as minimax_router


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title="Minimax Algorithms API",
        version="1.1.0",
        description="API para execucao visual do Minimax",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(minimax_router, prefix="/api")

    @app.get("/api/health", tags=["Health"])
    async def healthcheck():
        return {"status": "ok"}

    return app


app = create_app()


if __name__ == "__main__":
    settings = get_settings()
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )
