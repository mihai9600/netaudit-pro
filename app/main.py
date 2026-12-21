from fastapi import FastAPI
from app.routers import health, configs

app = FastAPI(title="NetAudit Pro API", version="0.1.0")
app.include_router(health.router, prefix="/api")
app.include_router(configs.router, prefix="/api")
