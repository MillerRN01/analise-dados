from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
import jwt

from config.settings import get_settings
from src.api.datasets import router as datasets_router, load_example_dataset
from src.api.auth import router as auth_router

settings = get_settings()

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s: %(message)s')
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    placeholders = ("troque", "gere-", "change-me", "admin", "password")
    if len(settings.jwt_secret) < 32 or any(value in settings.jwt_secret.lower() for value in placeholders):
        raise RuntimeError("JWT_SECRET deve ser unico e ter pelo menos 32 caracteres")
    if not settings.admin_user or len(settings.admin_pass) < 12 or any(value in settings.admin_pass.lower() for value in placeholders):
        raise RuntimeError("Configure ADMIN_USER e uma ADMIN_PASS forte com pelo menos 12 caracteres")
    if settings.environment == "production" and settings.cors_origins.strip() == "*":
        raise RuntimeError("CORS_ORIGINS deve ser restrito em producao")
    load_example_dataset()
    yield


app = FastAPI(title=settings.app_name, debug=settings.debug, lifespan=lifespan)

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()] if settings.cors_origins != "*" else ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=[] if origins == ["*"] and settings.environment == "production" else origins,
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
            jwt.decode(auth[7:], settings.jwt_secret, algorithms=["HS256"])
            return await call_next(request)
        except jwt.PyJWTError:
            pass
    return JSONResponse(status_code=401, content={"detail": "Nao autorizado"})


app.include_router(auth_router)
app.include_router(datasets_router)


@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}


@app.get("/", response_class=HTMLResponse)
def root():
    return "<html><body style='font-family:sans-serif;padding:2rem'><h1>API online</h1><p>Documentacao em <a href='/docs'>/docs</a></p></body></html>"

