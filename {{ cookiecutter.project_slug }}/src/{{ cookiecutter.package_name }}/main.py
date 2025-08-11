from fastapi import FastAPI
from .config import settings
from .logging_conf import setup_logging
from .routers import api_router

setup_logging(settings.log_level)

app = FastAPI(title="{{ cookiecutter.project_name }}")
app.include_router(api_router)

@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to {{ cookiecutter.project_name }}"}