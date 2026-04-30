from datetime import datetime

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import repository
from app.routes.datasets import router as datasets_router
from app.utils.sample_data import generate_sample_dataset

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="AI-powered academic research paper trend analysis",
    version=settings.version,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials="*" not in settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(datasets_router)


@app.get("/")
async def root():
    return {"message": settings.app_name, "version": settings.version}


@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "mongo_configured": repository.enabled,
        "mongo_connected": repository.ping() if repository.enabled else False,
    }


if __name__ == "__main__":
    generate_sample_dataset()
    uvicorn.run(app, host="0.0.0.0", port=settings.port)
