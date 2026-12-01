import csv
from pathlib import Path

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from config.settings import get_settings
from src.api.datasets import router as datasets_router, load_example_dataset

settings = get_settings()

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
async def api_key_guard(request: Request, call_next):
    if settings.api_key and request.url.path not in ("/health", "/"):
        if request.headers.get("X-API-Key") != settings.api_key:
            raise HTTPException(status_code=401, detail="API key invalida ou ausente")
    return await call_next(request)


app.include_router(datasets_router)


@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}


@app.get("/", response_class=HTMLResponse)
def root():
    return "<html><body style='font-family:sans-serif;padding:2rem'><h1>API online</h1><p>Documentacao em <a href='/docs'>/docs</a></p></body></html>"
