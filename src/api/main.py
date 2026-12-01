import csv
import os
from pathlib import Path

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from config.settings import get_settings
from src.api.datasets import router as datasets_router, load_example_dataset
from src.api.auth import router as auth_router

settings = get_settings()

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s: %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name, debug=settings.debug)

origins = [o.strip() for o in settings.cors_origins.split(",")] if settings.cors_origins != "*" else []
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins if origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def auth_guard(request: Request, call_next):
    if request.url.path in ("/health", "/", "/docs", "/openapi.json", "/auth/login"):
        return await call_next(request)
    if settings.api_key and request.headers.get("X-API-Key") == settings.api_key:
        return await call_next(request)
    auth = request.headers.get("Authorization", "")
    if auth.startswith("Bearer "):
        try:
            import jwt
            jwt.decode(auth[7:], os.getenv("JWT_SECRET", "change-me-in-production"), algorithms=["HS256"])
            return await call_next(request)
        except Exception:
            pass
    if not settings.api_key and not os.getenv("JWT_SECRET"):
        return await call_next(request)
    raise HTTPException(status_code=401, detail="Nao autorizado")


app.include_router(auth_router)
app.include_router(datasets_router)


@app.on_event("startup")
def on_startup():
    load_example_dataset()


@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}


@app.get("/", response_class=HTMLResponse)
def root():
    return "<html><body style='font-family:sans-serif;padding:2rem'><h1>API online</h1><p>Documentacao em <a href='/docs'>/docs</a></p></body></html>"

